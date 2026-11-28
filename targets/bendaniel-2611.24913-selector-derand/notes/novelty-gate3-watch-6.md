# Gate 3 Fresh (<1h) Live Novelty Check — `bendaniel-2611.24913-selector-derand`

- **Reviewer:** `watch-6`
- **Target:** `targets/bendaniel-2611.24913-selector-derand/` (`arXiv:2611.24913v2` [`cs.CC`], Sebastian Ben Daniel, *Sharp Bounds for Selector Advice and Oblivious Equilibrium Search*, §1 `L349–352` & §5 `fc:efficient` — Theorem 1.4 / Theorem 5.1 under fixed-size nondeterministic HSGs $\mathrm{HSG}_{\mathrm{lin}\text{-}\mathrm{NSIZE}}(\delta)$ or $\mathrm{HSG}_{\mathrm{poly}\text{-}\mathrm{NSIZE}}(c)$)
- **Charter Classification Label:** `written proof, internally audited` (from Pass-3 `AUDIT.md`)
- **Checked (UTC):** `2026-11-28T09:59:13Z–09:59:29Z`
- **Verdict:** **PASS — UNCONTESTED**

## Verified Deliverables & Computation
- **Required files verified on disk:**
  - `targets/bendaniel-2611.24913-selector-derand/TARGET.md`
  - `targets/bendaniel-2611.24913-selector-derand/PROOF.md`
  - `targets/bendaniel-2611.24913-selector-derand/AUDIT.md` (Pass 3 — `PASS`, `written proof, internally audited`)
  - `targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.py`
- **Checker execution:** `.venv/bin/python -u targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.py` -> `PASS` (`CHECK1_EXIT:0`: `SOURCE_CHECK`, `KING_WITNESS_EXHAUSTIVE`, `AFFINE_HSG_PADDING`, `GS_GAP_EXACT`, `PARAMS_POTENTIAL_EXACT`).

## Fresh (<1h) Live Novelty Checks
1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.24913" "Ben-Daniel" "selector" --max-per-file 3 --max-total 30`: matched generic `"selector"` usages in unrelated problems (`cameron-clow-twok2-free-path-perfect`, `Argus-AiTeam` `175`/`373`, `atlas-lean`, `MATHSOLVE`, `plasma-ai/erdos`, `trureturing`) and `0` matches on `2611.24913` / `Ben-Daniel`.
   - `grep -Ein "2611\.24913|Ben-Daniel|fixed-size.*HSG"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches.
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.24913`: `2611.24913v2` (`2026-11-19T09:36:29Z`) remains the latest/sole revised version (note: also surfaced on `search_web` under its earlier v1 title *A Sharp Quadratic Bound for the Advice Complexity of Selectors*).
   - `search_query=au:Ben-Daniel`: only unrelated photonics preprint `2507.04484v1`.
3. **GitHub Live Search:**
   - `gh search repos`: `"2611.24913"`, `"selector-derand"`, `"Ben-Daniel HSG"` -> `[]`.
   - `gh search code`: `'"2611.24913"'` -> `[]`; `'"HSG_lin" OR "nondeterministic HSG" "selector"'` -> `[]`; unquoted `2611.24913` -> only `qiao-925/news-digest` (`docs/news-digest-2026-11-19..20.md`), `oviedoca/assistant` (`data/llm-news/arxiv/2026-11-19/articles.json`), and unrelated formant/CSV files (`RAP-group/empathy_intonation_perc`, `gkaretka/cvrp_results`, `gabriel-fonseca-repo/comp-distribuida`).
4. **AIRR (`airr.science`) & `lluiseriksson/*`:**
   - `gh api repos/arr-research/arr-research.github.io/commits?per_page=10` (commits through `9701365`, `2026-11-28T09:59:10Z`, `#618` `ARR-2026-38N08KQDGM9158PT` Steinhaus–Trybula Barriers) & `users/lluiseriksson/repos?sort=pushed&per_page=10` (`09:53:19Z`, `split-graph-2pebbling`): `0` matches.
5. **External Registries & Feeds:**
   - **OpenAlex:** `W7236744402` (*Sharp Bounds for Selector Advice and Oblivious Equilibrium Search*), `cited_by_count: 0`.
   - **DataCite:** `10.48550/arxiv.2611.24913` `citations: 0`.
   - **Zenodo / Crossref / ECCC 2026 (`2611.24913: 0`, `Ben-Daniel: 0`) / HexagonMath RSS (`hexagonmath.org/rss/all`) / Papex (`papex.org/sitemaps/records-1.xml`) / `search_web`:** `0` relevant settlements.

## Coverage Limits
- Private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside automated coverage.
