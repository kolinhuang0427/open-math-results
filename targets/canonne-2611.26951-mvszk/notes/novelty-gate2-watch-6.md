# Gate 2 Live Novelty Check — `canonne-2611.26951-mvszk`

- **Reviewer:** `watch-6`
- **Target:** `targets/canonne-2611.26951-mvszk/` (`arXiv:2611.26951v1` [`cs.CC`], Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, & Joy Qiping Yang, *Verification of Statistical Properties: Redefining the Possible*, §2.1 `main.tex` L253–255 Open Problem 2 — no general `HVSZK -> MVSZK` compiler for distribution verification, `MVSZK -> 0-prover tester` reduction, and zero-communication / honest-coin public-coin characterizations)
- **Checked (UTC):** `2026-11-28T12:05:59Z–12:06:19Z`
- **Verdict:** **PASS — UNCONTESTED**

## Live Checks Performed

1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.26951" "MVSZK" "HVSZK" --max-per-file 3 --max-total 20`: matched `5` lines across `3/1,421` files — only `watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` tracking `2611.26951v1` itself.
   - `grep -Ein "2611\.26951|MVSZK|HVSZK"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches (`GREP_0`).
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.26951`: `2611.26951v1` (`2026-11-20T01:04:11Z`) sole version.
3. **GitHub Live Search & Watched Repos:**
   - `gh search repos`: `"MVSZK"`, `"HVSZK"`, `"2611.26951"` -> `[]`.
   - `gh search code`: `'"HVSZK" "distribution"'` `[]`; `'"2611.26951"'` `[]`; `'"MVSZK"'` -> `1` unrelated hit (`javierleonglez/terrorgym-webapp` `terrorgym.pen`).
   - `arr-research/arr-research.github.io` commits (through `#622` `11:25:29Z`), `users/lluiseriksson/repos` (`11:51:05Z`, `lean-2d-yang-mills`, `lean-ym-flow`), and `repos/joshlf/pnp/commits` (`ab2752e` `11:40:03Z` Nisan-Wigderson PRG / Buss S1^2 witnessing): `0` matches.
4. **External Registries & Feeds:**
   - **OpenAlex:** `W7238771209`, `cited_by_count: 0`.
   - **DataCite:** `10.48550/arxiv.2611.26951` `citations: 0`.
   - **Zenodo / Crossref:** `0` relevant hits (unrelated registry/catalog matches only).
   - **ECCC 2026 (`2611.26951: 0`, `MVSZK: 0`, `HVSZK: 0`) / HexagonMath RSS (`0`) / Papex (`0`) / `search_web` (`0`):** clear.

## Coverage Limits
- Private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside automated coverage.
