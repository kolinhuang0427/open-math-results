# Gate 2 Live Novelty Check — `grune-2611.11375-lop-converse`

- **Reviewer:** `watch-6`
- **Target:** `targets/grune-2611.11375-lop-converse/` (`arXiv:2611.11375v1` [`cs.CC, cs.DM, math.CO, math.OC`], Christoph Grüne, James B. Orlin, & Lasse Wulf, *Linear Objective Problems: A Complexity Framework for Bilevel Optimization*, §8 Conclusion `src/conclusion.tex` L38–39 & §3.2.3 `src/framework.tex` L639–677 — non-uniform $\mathsf{NP\text{-}S}/\mathrm{poly}$ & double-relativization refutations of the converse of `lem:LOP-complete-derived-NPS` for unrestricted $\mathbb{Z}_{\ge 0}$ weights, bit-scaling Turing barrier, and structural thresholds)
- **Checked (UTC):** `2026-11-28T12:31:16Z–12:31:38Z`
- **Verdict:** **PASS — UNCONTESTED**

## Live Checks Performed

1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.11375" "LOP-complete" "Linear Objective Problems" "tight SE-reduction" --max-per-file 3 --max-total 20`: matched `8` lines across `4/1,422` files — strictly `watch/snapshots/arxiv/{arxiv_submissions.{json,md},last_sweep_report.json,state.json}` tracking `2611.11375v1`.
   - `grep -Ein "2611\.11375|LOP-complete|Linear Objective Problems|Grüne.*Wulf"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches (`GREP_0`).
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.11375`: `2611.11375v1` (`2026-11-08T13:35:17Z`) sole version.
   - `au:Wulf AND cat:cs.CC`: `2611.11375v1` is the latest (`2605.13488v2`, `2602.12350v1` earlier).
3. **GitHub Live Search & Watched Repos:**
   - `gh search repos`: `"2611.11375"`, `"Linear Objective Problems"` -> `[]`; `"LOP-complete"` -> `3` unrelated gaming/tree-lopping repos.
   - `gh search code`: `'"2611.11375"'` `[]`; `'"LOP-complete" OR "lem:LOP-complete-derived-NPS"'` `[]`; unquoted `2611.11375` -> only `ehijano/rss_fetch`, `wang2000star/paper-daily`, and unrelated CSV/TSV files.
   - `arr-research/arr-research.github.io` commits (through `#623` `12:28:36Z` `ARR-2026-0CWGGAA55A87XAZ9` Schatten-q Crouzeix Constants), `users/lluiseriksson/repos` (`11:51:05Z`), `repos/joshlf/pnp/commits` (`6876ef2` `12:23:21Z`): `0` matches.
4. **External Registries & Feeds:**
   - **OpenAlex:** `W7225702948` (*Linear Objective Problems: A Complexity Framework for Bilevel Optimization*), `cited_by_count: 0`.
   - **DataCite:** `10.48550/arxiv.2611.11375` `citations: 0`.
   - **Zenodo (`0`) / Crossref (`0` relevant) / ECCC 2026 (`2611.11375`, `Linear Objective Problems`, `Orlin`, `Wulf`, `Grüne`/`Grune`: all `0`) / HexagonMath RSS (`0`) / Papex (`0`) / `search_web` (`0`):** clear.

## Coverage Limits
- Private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside automated coverage.
