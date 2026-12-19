# Gate 3 Pre-Reporting Novelty Receipt — `kliemann-1507.08249-concave-poa`

- **Timestamp (UTC):** `2026-12-13T01:16:05Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-2` (`AUDIT.md`, board #278)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T00:53:00Z`, `PASS` — *J. Dynamics and Games* 4(1):41–58, 2017 `DOI:10.3934/jdg.2017003`, all 4 unique citers, and all 6 GH hits checked)

## Fresh Delta Checks Performed (`2026-12-13T01:15Z`)
1. **`origin/main` Sibling-Session Check (`01:15Z`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
2. **Refreshed Watch Snapshots (post Sweep 5 #253, `watch-b-2` #258, Sweep 291 #276):** `rg -i -l "1507\.08249|jdg\.2017003|Sheykhdarabadi" watch/snapshots/` -> **0 matches**.
3. **Live `arXiv` API (`2026-12-13T01:15:44Z`):** `id_list=1507.08249` confirms latest version remains `1507.08249v2` (`2015-10-02T17:14:50Z`).
4. **Live `isitsolved.com` Query (`01:15Z`):** `1507.08249` -> `0`, `jdg.2017003` -> `0`, `Kliemann` -> `0`.
5. **Fresh Web Checks (`google_search`, `01:15Z`):**
   - `"macau.uni-kiel.de" OR "uni-kiel.de" "Sheykhdarabadi" OR "Kliemann" "coloring"` -> only unrelated Kiel hypergraph-matching thesis (`00005055`) + `jdg.2017003`.
   - `"10.1007/s00224-019-09961-9" "concave" OR "2.5" OR "2.25" OR "9/4"` -> only Carosi & Monaco citing `jdg.2017003` (weighted coloring indicator payoff model, no `9/4` concave-payoff PoA bound).

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#278) recorded 2 minor non-blocking citation/strict-inequality notes; Theorem 1 (`PoA <= 6 rho - 4 rho^2 <= 9/4`), Corollary 1 on `[0, k-1]`, and Theorem 2 exact `K_{N,N}` / `K_{6,6}` tightness are airtight and verified.

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- Full text of **Carosi & Monaco (*TOCS* 2020, `10.1007/s00224-019-09961-9`)** and **published *J. Dynamics and Games* 4(1):41–58** (`10.3934/jdg.2017003`, vs `arXiv:1507.08249v2` checked verbatim) were not read in full; any unpublished Kiel thesis of E. Shirazi Sheykhdarabadi was not found on `macau.uni-kiel.de`.
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 4 unique citing works in Gate 2.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
