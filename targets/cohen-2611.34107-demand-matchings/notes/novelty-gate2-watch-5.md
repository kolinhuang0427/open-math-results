# Gate 2 Novelty Check — `cohen-2611.34107-demand-matchings` (`watch-5`)

- **Timestamp:** `2026-11-27T22:46:48Z`
- **Verdict:** **PASS — `OPEN / UNCONTESTED`**
- **Target:** Johanne Cohen, Yannis Manoussakis, Hong Phong Pham, and Zsolt Tuza, *"Tropical and maximum colorful matchings in vertex-colored graphs"*, `arXiv:2611.34107v1` (`2026-11-25T10:12:46Z`), Section 7 (`redaction-article.tex` L2104) — extending `th:MaxTM`, `th:red`, and the auxiliary-graph reductions to color demands $k_\eta \ge 1$.

## Verification Receipts

1. **`watch/snapshots/` (`novelty_grep.py "2611.34107" "Manoussakis" "tropical matching" "colorful matching" "MaxTM"` across `865` files):**
   - `9` lines across `3/865` files (`arxiv_submissions.{json,md}`, `state.json` entries for `2611.34107v1` only). `0` settlements.
2. **Live GitHub (`gh search` & `trureturing`):**
   - `gh search issues/prs/repos "2611.34107"`: `0` hits each.
   - `gh search code "2611.34107"`: `11` hits (`isLinXu/paper-list`, `qiao-925/news-digest`, `ehijano/rss_fetch`, `srinidevar/cs_research_papers`, `mghnasiri/PORID` digests + unrelated numeric CSV).
   - `the-omega-institute/trureturing` PRs up to `#35021`: `0` hits.
3. **arXiv API (`export.arxiv.org`):**
   - `id_list=2611.34107`: `2611.34107v1` (`2026-11-25T10:12:46Z`) sole version.
   - `all:"demand matchings" OR all:"MaxTM" OR (all:"target matching" AND all:"demand")`: unrelated demand-matching approximation / marketplace papers only.
4. **Citations & Preprints (OpenAlex / OpenCitations / Zenodo / Crossref):**
   - OpenAlex `W7240062636` (`10.48550/arXiv.2611.34107`): `cited_by_count: 0`.
   - OpenCitations (`10.48550/arXiv.2611.34107`): `200 []`.
   - Zenodo (`2611.34107`): `0` hits. (Crossref `404`.)
5. **ECCC & Conference Web Search (`search_web`):**
   - Query `"2611.34107" OR ("demand matchings" "MaxTM" OR "target matchings" ("Cohen" OR "2611.34107" OR ECCC OR SODA OR STOC OR FOCS OR ESA))` returned only `arXiv:2611.34107` itself (`0` follow-up settlements).
