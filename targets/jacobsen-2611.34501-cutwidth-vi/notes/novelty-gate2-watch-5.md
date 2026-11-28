# Gate 2 Novelty Check — `jacobsen-2611.34501-cutwidth-vi` (`watch-5`)

- **Timestamp:** `2026-11-27T22:06:10Z`
- **Verdict:** **PASS — `OPEN / UNCONTESTED`**
- **Target:** Klara Jacobsen, Klaus Jansen, Lis Pirotton, and Björn Schumacher, *"New Insights into the Parameterized Complexity of Cutwidth"*, `arXiv:2611.34501v1` (`2026-11-25T14:54:52Z`, SOFSEM 2027), Section 6 (`arxiv_1_.tex` L696–699) — whether $\mathrm{Cutwidth}$ parameterized by vertex integrity is in $\mathrm{FPT}$.

## Verification Receipts

1. **`watch/snapshots/` (`novelty_grep.py "2611.34501" "Jacobsen" "vertex integrity" "cutwidth"` across `865` files):**
   - `14` lines across `5/865` files: `2611.34501v1` in `arxiv_submissions.{json,md}` and `state.json`, plus unrelated `jacobsen_2016` lattice constant and `eliottcassidy2000` spine cutwidth censuses. `0` settlements.
2. **Live GitHub (`gh search` & `gh api`):**
   - `gh search issues/prs/repos "2611.34501"`: `0` hits each.
   - `gh search code "2611.34501"`: `11` hits (`qiao-925/news-digest`, `ehijano/rss_fetch`, `rainwangphy/TCSScholar` digests + unrelated CSV floats).
   - `gh search code "cutwidth" "vertex integrity"`: `srinidevar/cs_research_papers` (`2611.34501` abstract), `vaclavblazej/parameters` (graph parameter catalog), and `bzy-nya/tcs-daily` (`2026-04-22`, verified via `gh api` to cover Capacitated Vertex Cover `arXiv:2604.18746`).
   - `the-omega-institute/trureturing` PRs up to `#35007`: `0` hits.
3. **arXiv API (`export.arxiv.org`):**
   - `id_list=2611.34501`: `2611.34501v1` (`2026-11-25T14:54:52Z`, SOFSEM 2027) sole version.
   - `all:"cutwidth" AND all:"vertex integrity"`: returns `2611.34501v1` alone.
4. **Citations & Preprints (OpenAlex / OpenCitations / Zenodo / Crossref):**
   - OpenAlex `W7240050962` (`10.48550/arXiv.2611.34501`): `cited_by_count: 0`.
   - OpenCitations (`10.48550/arXiv.2611.34501`): `200 []`.
   - Zenodo (`2611.34501`): `0` hits. (Crossref `404`.)
5. **ECCC & Conference Web Search (`search_web`):**
   - Query for `"2611.34501"` and `"cutwidth" "vertex integrity" ("FPT" OR "fixed-parameter" OR "Jacobsen")` across ECCC/STOC/FOCS/SODA/IPEC/ICALP/STACS returned only `arXiv:2611.34501` / `papers.cool` mirror (`0` follow-up settlements).
