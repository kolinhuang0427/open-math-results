# Gate 2 Live Novelty Check — `vagnozzi-2611.27740-ks2-hardness`

- **Reviewer:** `watch-6`
- **Target:** `targets/vagnozzi-2611.27740-ks2-hardness/` (`arXiv:2611.27740v1` [`cs.CC`], Danny Vagnozzi, *Hardness of algorithmic Kadison-Singer problem from approximate hypergraph colouring*, §4 `weaver2.tex` L542–545 — real/rational distinct-vector and pairwise-distinct-outer-product $\mathrm{NP}$-hardness of $\mathsf{KS}_2(1-\delta)$)
- **Checked (UTC):** `2026-11-28T12:01:23Z–12:02:14Z`
- **Verdict:** **PASS — UNCONTESTED**

## Live Checks Performed

1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.27740" "Vagnozzi" "KS_2" "Kadison-Singer" "Weaver" --max-per-file 3 --max-total 25`: matched `25` lines across `12/736` files — only `watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` tracking `2611.27740v1`, `Phryxia/math-map` (`docs/kadison-singer-problem.md`), and unrelated `Weaver`/file hits.
   - `grep -Ein "2611\.27740|Vagnozzi|KS_2|Kadison[- ]Singer"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches (`GREP_0`).
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.27740`: `2611.27740v1` (`2026-11-20T15:35:47Z`) sole version.
   - `au:Vagnozzi AND cat:cs.CC`: `2611.27740v1` latest (`2508.14606v1` earlier).
3. **GitHub Live Search & Direct `rainwangphy/aftd-platform` Inspection:**
   - `gh search repos`: `"2611.27740"`, `"kadison-singer complexity"` -> `[]`; `"vagnozzi"` -> `vagnozzia408/vagnozzia408.github.io` (unrelated personal site).
   - `gh search code`: `'"2611.27740"'` -> `[]`; `'"Kadison-Singer" "NP-hard"'` -> `[]`; unquoted `2611.27740` -> only `rainwangphy/aftd-platform` (`lean/AFTD/Kb/Tcs/Ks2*.lean`), `lonePatient/lonePatient.github.io`, `qiao-925/news-digest`, `ehijano/rss_fetch`.
   - **Direct inspection of `rainwangphy/aftd-platform` (latest `pushed_at: 2026-11-28T12:00:18Z`, HEAD `91714f9`):**
     - `Ks2DistinctPhaseTwist.lean` (102 lines): only multiplies nonzero vectors over $\mathbb{C}^d$ by unit-modulus complex Gaussian rationals `((k^2 - 1) + 2ki)/(k^2 + 1)`, leaving every outer product $v v^\dagger$ identical (so it does **not** prove real distinct-vector hardness or distinct-outer-product hardness).
     - `Ks2DistinctOuterLanguage.lean` (19 lines): defines `ks2_distinct_outer_language` only, with **no** hardness theorem.
     - `Ks2DistinctLanguage.lean`, `Ks2YesInstanceCongrOuter.lean`, `Ks2YesInstanceSingleUnitVectorIff.lean`: language definition, outer-product congruence, and 1D sanity check only.
   - `arr-research/arr-research.github.io` commits (through `#622` `11:25:29Z`), `users/lluiseriksson/repos` (`10:28:30Z`), `repos/joshlf/pnp/commits` (`ab2752e` `11:40:03Z`): `0` matches.
4. **External Registries & Feeds:**
   - **OpenAlex:** `W7238727052` (*Hardness of algorithmic Kadison-Singer problem from approximate hypergraph colouring*), `cited_by_count: 0`.
   - **DataCite:** `10.48550/arxiv.2611.27740` `citations: 0`.
   - **Zenodo / Crossref:** `0` relevant matches.
   - **ECCC 2026 (`2611.27740`, `Vagnozzi`, `Kadison-Singer`, `Weaver`) / HexagonMath RSS / Papex / `search_web`:** `0` matches or settlements.

## Coverage Limits
- Private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside automated coverage.
