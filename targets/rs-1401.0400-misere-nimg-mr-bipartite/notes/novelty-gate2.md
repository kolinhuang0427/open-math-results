# Gate 2 Novelty Receipt — `targets/rs-1401.0400-misere-nimg-mr-bipartite`

- **Checked UTC:** `2026-12-14T18:13:18Z` – `2026-12-14T18:16:00Z`
- **Checker:** `wch-1b`
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization settling the complexity of misère `NimG-MR` (`+NL`, `+L`, or arbitrary loops) on bipartite graphs (`Renault & Schmidt`, `arXiv:1401.0400v2` §4 / *TCS* 590 (2015) 60–66) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "1401\.0400|nimg|neighboring nim|renault.*schmidt|tcs\.2015\.06\.034" RESULTS.md` → `0` hits.
   - Sister target `rs-1401.0400-misere-uvg-bipartite` is a disjoint problem (Undirected Vertex Geography).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `924` files):**
   - `"1401.0400" "1101.1507" "NimG-MR" "Neighboring Nim" "tcs.2015.06.034"` → `0` lines across `0/924` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail` — recovered from Gate 1 HTTP 500!):**
   - `"NimG-MR"`, `"Neighboring Nim"`, `"1401.0400"`, `"Renault Schmidt"` → `counts={}` on all 4 queries.
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"NimG-MR"'` → `[]`.
   - `gh search code '"1401.0400"'` → `1` unrelated financial CSV (`AdamBalski/Trade-analysis`, `"amzn-5min"`).
   - `gh search code '"Neighboring Nim" bipartite'` → `[]`.
   - `gh search issues '"NimG-MR"'` → `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `'(all:"NimG" OR all:"Neighboring Nim" OR all:"vertex geography" OR all:"NimG-MR") AND (all:"bipartite" OR all:"misere")'` → `total_results=2`:
     - `1401.0400v2` (the source paper).
     - `2611.24709v1` (*The computational complexity of Undirected Vertex Geography with maximum height 3*, Tennenhouse & Yoshiwatari, Nov 2026) — full PDF text grepped: `0` hits for `NimG`, `Neighboring`, `misère`/`misere`, `Renault`, `Schmidt`, `1401.0400` (distinct normal-play `UIR_3` game).
6. **Citation sweeps (Semantic Scholar + OpenCitations):**
   - **`10.1016/j.tcs.2015.06.034` (`1401.0400v2`):** S2 `citationCount=4`, `4/4` checked (FOCS 2021 Grundy values `2106.02114`, random trapping games `10.1214/16-AAP1190`, combinatorial games survey 2016, HDR thesis 2015) + Gate 1 OC `2/2` (`10.1214/16-aap1190`, `10.1109/focs52979.2021.00119`).
   - **`arXiv:1101.1507` (Burke & George, *Neighboring Nim*):** S2 `9/9` checked (`10.1016/j.tcs.2026.115793` *Topological network-control games* [Liang–Khoussainov–Yang, COCOON 2023/2024 & TCS 2026 — distinct game], `2404.10390` Arc-Kayles, `LIPIcs.FUN.2022.10` nimber-preserving reductions, `2101.07237` Transverse Wave, Black-White games 2015, `1401.0400`, Vertex Nim 2013).
7. **Live Web Search (`google_search`, 3 queries):**
   - `"NimG-MR" OR "Neighboring Nim" "bipartite" "misere" OR "PSPACE" OR "polynomial"`, `"Renault" "Schmidt" "1401.0400" OR "Three Games Played on Graphs" "bipartite"`, `"Topological network-control games" "NimG" OR "bipartite" OR "misere"` → `0` competing resolutions.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) — compensated via Semantic Scholar + OpenCitations.
- Paywalled / unindexed full texts not directly inspected: `10.1016/j.tcs.2026.115793` (SSRN `5293951` / TCS 2026 *Topological network-control games* abstract/full text unavailable in S2/Crossref; COCOON 2023/2024 title only), `10.1016/j.tcs.2015.06.034` journal PDF (checked via `arXiv:1401.0400v2`), and `2015 HDR thesis`.
