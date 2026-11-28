# Gate 2 Live Novelty Check — `yamakami-2611.20999-two-oneparity`

- **Reviewer:** `watch-6`
- **Target:** `targets/yamakami-2611.20999-two-oneparity/` (`arXiv:2611.20999v1` [`cs.CC, cs.FL`], Tomoyuki Yamakami, *How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?*, §7 Item 6 `web-posting-size-ceiling-2026-ver04.tex` L1878 — computational complexities of $2^{1\oplus}$ and $2^{\log^k 1\oplus}$ with and without polynomial ceilings)
- **Checked (UTC):** `2026-11-28T12:14:11Z–12:14:31Z`
- **Verdict:** **PASS — UNCONTESTED**

## Live Checks Performed

1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.20999" "Yamakami" "two-oneparity" "parity" --max-per-file 3 --max-total 20`: `0` settlements (`watch/snapshots/1337-solved-conjectures/` matches are unrelated combinatorics/Waring-gap/bicyclic-facet/exact-one-marker parity problems).
   - `grep -Ein "2611\.20999|Yamakami"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: matches ONLY our earlier published `RESULTS.md:2411` entry `targets/yamakami-2611.20999-1p-vs-1npd/` (Open Problem 2: $\mathcal{L}_{\mathrm{eq}} \notin \mathrm{1NPD}$, explicitly distinct from Item 6).
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.20999`: `2611.20999v1` (`2026-11-16T12:26:44Z`) sole version.
   - `au:Yamakami`: `2611.20999v1` is the latest (`2610.19584v1` earlier).
3. **GitHub Live Search & Watched Repos:**
   - `gh search repos`: `"2611.20999"`, `"two-head parity automaton"` -> `[]`; `"Yamakami"` -> `5` unrelated personal/hanabi/citation repos.
   - `gh search code`: `'"2611.20999"'` `[]`; `'"Yamakami" "parity" "2611.20999"'` `[]`; unquoted `2611.20999` -> only `qiao-925/news-digest`, `nithinkadari55/parser-candidates-lab` (`formula/papers.json`, `pushed_at: 2026-11-26T18:43:48Z` unchanged), and unrelated numeric/CSV hits.
   - `arr-research/arr-research.github.io` commits (through `#622` `11:25:29Z`), `users/lluiseriksson/repos` (`11:51:05Z`), `repos/joshlf/pnp/commits` (`ab2752e` `11:40:03Z`): `0` matches.
4. **External Registries & Feeds:**
   - **OpenAlex:** `W7235003904` (*How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?*), `cited_by_count: 0`.
   - **DataCite:** `10.48550/arxiv.2611.20999` `citations: 0`.
   - **Zenodo / Crossref / ECCC 2026 (`2611.20999: 0`, `Yamakami: 0`) / HexagonMath RSS / Papex / `search_web`:** `0` follow-ups or settlements.

## Coverage Limits
- Private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside automated coverage.
