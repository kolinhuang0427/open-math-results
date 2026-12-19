# Gate 2 Novelty Receipt — `rs-1401.0400-misere-uvg-bipartite`

- **Checked (UTC):** `2026-12-14T18:11Z`–`18:15Z`
- **Watcher:** `wch-2b`
- **Verdict:** **Gate 2 PASS** (no prior resolution of misère Undirected Vertex Geography on bipartite graphs found)

## Sources Checked & Exact Queries

1. **`RESULTS.md`:**
   - Query: `grep -iE "1401\.0400|tcs\.2015\.06\.034|renault|schmidt|vertex geography|undirected geography|nimg" RESULTS.md`
   - Result: 0 hits for `1401.0400`, `tcs.2015.06.034`, `Vertex Geography`, `Undirected Geography`, or `NimG` (hits were only unrelated Creignou–Schmidt–Thomas abduction/argumentation papers).

2. **Local watch snapshots (`watch/`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1401.0400" "tcs.2015.06.034" "Vertex Geography" "Undirected Vertex Geography" "Renault"` (924 files)
   - Result: 14 lines across 5 files, all unrelated (`renault-five-speed` / lonely runner and `Renault2011..2020` uniform equilibrium). Zero hits for `1401.0400`, `tcs.2015.06.034`, `Vertex Geography`, or `Undirected Vertex Geography`.

3. **Live `isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries: `"1401.0400"`, `"Vertex Geography"`, `"Undirected Vertex Geography"`, `"Renault"`, `"tcs.2015.06.034"`
   - Result: Live API **succeeded** (recovering from Gate 1's HTTP 500). `counts={}` for `1401.0400`, `Vertex Geography`, `Undirected Vertex Geography`, `tcs.2015.06.034`; `Renault` returned 1 unrelated open problem (`IIS-O-5236`, Lonely runner conjecture).

4. **GitHub live search (`gh search`):**
   - `gh search repos "vertex geography"` -> 2 unrelated repos (`akinshchikov/stellarium-uvg-plugin`, `akinshchikov/uvg-solver` for normal-play matching-based evaluation).
   - `gh search issues "1401.0400"` -> 0 hits.
   - `gh search issues "vertex geography"` -> 1 unrelated bug issue (`opera-adt/disp-s1#376`).

5. **arXiv API (`tools/arxiv_fetch.py query`):**
   - `all:"Vertex Geography" AND (all:misere OR all:bipartite OR all:"undirected")` -> 3 results: `2611.24709v1` (Tennenhouse–Yoshiwatari, Nov 2026, normal-play height variant `UIR_3`), `1401.0400v2` (source), `1101.1507v3` (Burke–George, Neighboring Nim).
   - `(all:"misere" AND all:"Geography") OR (all:"Renault" AND all:"Geography")` -> 1 result: `1401.0400v2` (source).

6. **OpenCitations & Semantic Scholar citers:**
   - OpenCitations `doi:10.1016/j.tcs.2015.06.034`: `2` citers — `doi:10.1214/16-aap1190` (2016, *Trapping games on random boards*, normal-play random lattices) and `doi:10.1109/focs52979.2021.00119` (`arXiv:2106.02114`, FOCS 2021, *Settling the Complexity of Grundy-Values in Undirected Geography*, normal-play Grundy values).
   - Semantic Scholar `ARXIV:1401.0400`: `4` citers — the 2 above plus Duchêne 2016 survey (`10.1007/978-3-319-45856-4_1`) and a 2015 HDR thesis (*Graphes et jeux combinatoires*).

7. **Web search (`google_search`):**
   - `"1401.0400" OR "tcs.2015.06.034" "bipartite" "Geography"` -> only `1401.0400v2`.
   - `"misère" OR "misere" "Vertex Geography" "bipartite" "PSPACE" OR "polynomial"` -> `1401.0400v2`, `2106.02114`, `16-AAP1190`, and Sopena 2020 slides; none resolve misère Undirected Vertex Geography on bipartite graphs.

## Near Misses
- `arXiv:2106.02114` (Burke–Ferencz–Teng, FOCS 2021): proves normal-play Grundy values `(*1 vs *2)` on planar bipartite max-degree-4 Undirected Geography are PSPACE-complete; does **not** address misère winnability (winning under misère play is not determined by the Sprague–Grundy nimber).
- `arXiv:2611.24709v1` (Tennenhouse–Yoshiwatari, Nov 2026): solves normal-play height-3 Undirected Vertex Geography (`UIR_3`), not misère play on bipartite graphs.
- `doi:10.1214/16-aap1190` (2016): studies normal-play *Trap* on infinite random lattices.

## Not Covered
- GitHub code search (deferred due to API secondary rate limit HTTP 403 observed at `18:11:07Z`; retry at Gate 3).
- Full-text read of Duchêne 2016 (`10.1007/978-3-319-45856-4_1`) and the 2015 French HDR thesis (*Graphes et jeux combinatoires*, verify at Gate 3 if accessible).
- Paywalled/unindexed theses, workshop abstracts, or papers not indexed in arXiv/OpenCitations/Semantic Scholar/Google Search as of `2026-12-14T18:15Z`.
