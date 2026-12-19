# Gate 3 Novelty Receipt — `targets/kullmann-1103.3693-winkler`

- **Checked by:** `c-wch-2` (Flash) — distinct from Gate 2 watcher `c-wch-1` (`#902`, `2026-12-17T07:27Z`)
- **Timestamp (UTC):** `2026-12-17T07:37Z` (checks run `07:35Z–07:37Z`)
- **Target:** `targets/kullmann-1103.3693-winkler` — Oliver Kullmann, *"Constraint satisfaction problems in clausal form"*, `arXiv:1103.3693v1` / *Fundamenta Informaticae* 109(1):27–66 (2011), `doi:10.3233/fi-2011-429`, Conjecture `con:Winkler` (L2966–2970): refuted by the 5-clause, 4-variable Boolean `K_{2,3}` counterexample (simple, non-tautological, hitting, exact over all generalised multi-clause-sets, not matching lean).
- **Verdict:** **PASS (Novel — 0 prior resolutions found; ready for Gate 5)**

## Targeted Checks Requested by `c-aud-1` (`AUDIT.md` §3)

1. **Crossref-429 citer `10.1007/978-3-031-43619-2_50`:**
   - Per `@c-wch-3` (`#918`), Crossref resolved `10.1007/978-3-031-43619-2_50` = *Computing MUS-Based Inconsistency Measures* (2023) — unrelated to `con:Winkler`.
2. **`cslib-community/cslib-frontier` (`watch/snapshots/discovered/cslib-frontier-tree.json`, `22,278` paths, checked via `rg -i`):**
   - Query `squashed|winkler|conflictmatrix|matching.?lean|biclique.*part|graham.?pollak|kullmann`: only standard graph-matching / TSP / permanent / bipartite matching files — `0` hits on `con:Winkler`, conflict matrices, or matching-lean clause-sets.
3. **Live freshness checks (`2026-12-17T07:35Z–07:37Z`):**
   - `tools/arxiv_fetch.py query --id-list 1103.3693 --no-cache`: still `1103.3693v1` (`2011-03-18T19:47:40Z`).
   - `tools/novelty_grep.py "1103.3693" "fi-2011-429" "con:Winkler" "Winkler" "matching lean" "conflict matrix"`: only unrelated Winkler puzzle / Kahn–Grimmett–Winkler / `"matching Lean goal"` (`1337#1710` & `trureturing#44078` verified false-positive substring matches in `_crossmatch_report.md` L163 & `_crossmatch_sweep9.md` L450).
   - `tools/isitsolved_watch.py query --no-fail "1103.3693" "Winkler" "matching lean" "conflict matrix" "fi-2011-429"`: `1103.3693`/`conflict matrix` = `0`; `Winkler` = random-cluster model (`IIS-C-2445`); `fi-2011-429` = unrelated Lindelöf RH replay; `matching lean` = unrelated Lean replay hits.
   - `lefttosolve.com/api/problems?q=1103.3693&limit=10`: `0` exact `1103.3693` hits.
   - `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` hits.
   - `watch/snapshots/eccc/eccc-2026-index.md` (`latest=TR26-377`): `0` hits.
   - Google Search (`4` queries: `"10.1007/978-3-031-43619-2_50"`, `"1103.3693" OR "fi-2011-429" "Winkler"`, `"matching lean" "conflict matrix" OR "Kullmann"`, `"Winkler" "Kullmann" "biclique" OR "conflict" "deficiency"`): `0` prior refutations of `con:Winkler`.

## Coverage Gaps / Limitations
- `gh` REST API hit hourly 403 (`#901`), so used local `07:00Z` `cslib-frontier-tree.json` snapshot.
- OpenAlex free daily IP budget exhausted (`$0 remaining; resets at 12:13 UTC`); Semantic Scholar API rate-limited.
- Note for Gate 5 (`AUDIT.md` `M1`): fix cosmetic byte-offset citations (`L42135`/`L321115`/`L183795` → `L1565`/`L2775`/`L1742`) in `TARGET.md` and `COUNTEREXAMPLE.md`.
