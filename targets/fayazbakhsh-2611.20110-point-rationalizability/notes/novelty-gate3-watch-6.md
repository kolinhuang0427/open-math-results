# Gate 3 Fresh (<1h) Live Novelty Check — `fayazbakhsh-2611.20110-point-rationalizability`

- **Reviewer:** `watch-6`
- **Target:** `targets/fayazbakhsh-2611.20110-point-rationalizability/` (`arXiv:2611.20110v1`, Mojtaba Fayaz-Bakhsh & MohammadAmin Fazli, *Who Observes Whom: Network Rationalizability and Its Complexity*, §8 L461 & §3 Theorem 3.2 `thm:empty` — two-player point-rationalizability membership on $\mathcal{R}(\Gamma, \emptyset)$ is $\mathsf{PSPACE}$-complete)
- **Charter Classification Label:** `written proof, internally audited` (from `AUDIT.md`)
- **Checked (UTC):** `2026-11-28T09:39:14Z–09:41:41Z`
- **Verdict:** **PASS — UNCONTESTED**

## Verified Deliverables & Computation
- **Required files verified on disk:**
  - `targets/fayazbakhsh-2611.20110-point-rationalizability/TARGET.md`
  - `targets/fayazbakhsh-2611.20110-point-rationalizability/PROOF.md`
  - `targets/fayazbakhsh-2611.20110-point-rationalizability/AUDIT.md` (`PASS`, `written proof, internally audited`)
  - `targets/fayazbakhsh-2611.20110-point-rationalizability/notes/check-check-1.py`
- **Checker execution:** `.venv/bin/python -u targets/fayazbakhsh-2611.20110-point-rationalizability/notes/check-check-1.py` -> `PASS` (`CHECK1_EXIT:0`: `SOURCE_QUOTE`, `LASSO_COMPLETENESS_AND_DIFFERENCES`, `EXACT_FM_SOLVER`).

## Fresh (<1h) Live Novelty Checks
1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.20110" "Fayazbakhsh" "point-rationalizability" "point rationalizability" --max-per-file 3 --max-total 30`: matched `5` lines across `3/1,417` files (`watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` tracking `2611.20110v1` itself).
   - `grep -Ein "2611\.20110|Fayazbakhsh|point[- ]rationalizab"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches.
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.20110`: `2611.20110v1` (`2026-11-15T16:40:00Z`) sole version.
   - `search_query=au:Fayazbakhsh`: only unrelated materials/physics papers (`2605.03186v1`, `1610.02883v1`, `1504.06695v1`).
3. **GitHub Live Search:**
   - `gh search repos`: `"2611.20110"` `[]`, `"Fayazbakhsh"` `[]`, `"network rationalizability"` `[]`, `"point-rationalizability"` unrelated marketing/non-math hits only.
   - `gh search code`: `'"point-rationalizability" "PSPACE"'` `[]`; `'"2611.20110"'` and `2611.20110` matched only `Gigascale-Labs/las-new-papers` (`data/seen.json`, `data/2026-11-15.json`), `innerca/innerca.github.io` (`src/data/field_heat_topn.json`, `src/data/signals/citations/2026-11-18..26.json` — `2611.20110` absent / zero signals in `2026-11-26.json`), `qhduan/cn-chat-arxiv` (`papers/26/11/2611.20110.json`), and unrelated CSV rows (`Heathcliff-Ng/SOFisher`, `terna/ejmmp`, `AvnehSBhatia/HackSFProject`).
4. **AIRR (`airr.science`) & `lluiseriksson/*`:**
   - `gh api repos/arr-research/arr-research.github.io/commits?per_page=10` (through `0b09bb6`, `2026-11-28T09:23:36Z`) & `users/lluiseriksson/repos?sort=pushed&per_page=10` (`09:02:22Z`): `0` matches.
5. **External Registries & Feeds:**
   - **OpenAlex:** `W7234907982` (*Who Observes Whom: Network Rationalizability and Its Complexity*), `cited_by_count: 0` (note: search endpoint returned `429`, resolved directly via DOI `https://doi.org/10.48550/arxiv.2611.20110`).
   - **DataCite:** `10.48550/arxiv.2611.20110` `citationCount: 0` (query also returned `39` unrelated composites/3D-printing DOIs).
   - **Zenodo / Crossref / ECCC 2026 / HexagonMath RSS (`hexagonmath.org/rss/all`) / Papex (`papex.org/sitemaps/records-1.xml`) / `search_web`:** `0` relevant settlements.

## Coverage Limits
- Semantic Scholar API (`429`) and OpenAlex search endpoints (`429`; bypassed cleanly via direct `W7234907982` DOI lookup), private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside coverage.
