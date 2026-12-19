# Gate 3 Novelty Receipt — `targets/gst-1210.7269-star-chordal`

- **Checked UTC:** `2026-12-14T18:10Z` – `2026-12-14T18:13Z`
- **Checker:** `wch-3b` (Gate 3 pre-report check; prior Gate 2 by `watch-2` at `2026-12-13T01:39Z`–`01:41Z`; blind Pro audit `aud-1` PASS `#536`)
- **Verdict:** **PASS** — no competing resolution of Groshaus–Soulignac–Terlisky (`arXiv:1210.7269v2` / *JGAA* 2014 `DOI:10.7155/jgaa.00326`, §8 Problem 1, L917–920: complexity of star $k$-coloring and star $k$-choosability on chordal and chordal $K_{k+2}$-free graphs, fixed $k \ge 2$) found across any checked source.

## Sources & Exact Queries

1. **Duplicate / orthogonality check (`RESULTS.md`, `targets/`):**
   - `grep -icE "1210\.7269|groshaus.*soulignac|star.*k-color.*chordal|star.*choosability.*chordal" RESULTS.md` -> `0`.
   - `ls targets/ | grep -E "1210\.7269|groshaus|star-chordal|lyons"` -> `gst-1210.7269-star-chordal` and `lyons2011-split-star-coloring` (reported).
   - **Orthogonality confirmed:** `targets/lyons2011-split-star-coloring` studies the *proper coloring with no bicolored $P_4$* definition on split/$2P_2$-free graphs (variable $k = \omega(G)$), citing `arXiv:2008.09415v6` and `arXiv:2606.25168`. GST (`arXiv:1210.7269v2`) defines a *star $k$-coloring* as a $k$-coloring with *no monochromatic maximal star* (biclique inside $N[v]$), fixed $k \ge 2$. Completely orthogonal problems.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 20` across `924` files):**
   - Queries: `"1210.7269" "Groshaus" "Soulignac" "Terlisky" "jgaa.00326" "star k-coloring" "star k-choosability"` -> **`0` lines across `0/924` files**.
   - Also inspected `watch/snapshots/discovered/last_sweep_report.json` (`wch3_sweep7_dec14`, `2026-12-14T17:44:56Z`–`17:49:05Z`): `code_star_k_coloring_chordal` had `total_count: 0`; `code_1210_7269` hits were numeric noise (`kitti_vis`, `3DMol`, `CLOCs`), `1203.2543.tex` (2012 paper), and `HeinrichHartmann/arxiv_meta` (2014 metadata).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1210.7269"`, `"star coloring chordal"`, `"star choosability chordal"` -> `counts={}` on all 3.
4. **Live GitHub Search (`gh search code` & `gh search issues`):**
   - `gh search code "1210.7269" --limit 10` -> numeric/dataset noise (`elastopya`, `Korg_data`, `Backflip_Dataset`).
   - `gh search code "Groshaus" "Soulignac" "star" --limit 10` -> bibliography/DBLP/metadata mirrors only (`dblp.yaml`, `sota/1203.2543`, `arxiv_meta`, `Tese`, `Research`, `GDMC2024`).
   - `gh search code '"star k-coloring" "chordal"' --limit 10` -> `0` hits.
   - `gh search issues "star coloring" --repo 1337isnot1337/solved-conjectures` -> `0` hits.
   - `gh search issues "1210.7269" --repo 1337isnot1337/solved-conjectures` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py` with `--no-cache`):**
   - `abs 1210.7269 --no-cache` -> still only `[v1]`, `[v2]` (Nov 2012).
   - `query 'all:"star" AND all:"chordal" AND (all:"choosability" OR all:"coloring") AND (all:"Groshaus" OR all:"Soulignac" OR all:"K_{k+2}" OR all:"clique")'` -> `total_results=3` (latest `2611.08534v1` & `2611.03906v1` proper conflict-free coloring; `1608.02389v5` $H$-topological intersection graphs — all orthogonal).
   - `query 'all:"1210.7269" OR (all:"Groshaus" AND all:"Soulignac") OR all:"biclique coloring"'` -> `total_results=1` (`1210.7269v2` itself).
6. **OpenCitations live (`api.opencitations.net/index/v2/citations/doi:10.7155/jgaa.00326`):**
   - Count still **`7`** (unchanged since Gate 2: `10.1111/itor.12307` 2016, `10.1007/s00453-015-0106-7` 2016, `10.5753/etc.2017.{3183,3203}` 2017, `10.1016/j.dam.2019.02.039` 2020, `10.1016/j.dam.2020.07.004` 2020, `10.1016/j.procs.2023.08.251` 2023). Zero new citers since 2023.
7. **Live Web Search (`google_search`):**
   - `"1210.7269" OR "Groshaus" "Soulignac" "Terlisky" "star k-coloring" OR "star k-choosability" chordal` -> only `1210.7269` itself.
   - `"star coloring" "chordal" "K_{k+2}-free" OR "Pi_2^p-complete" OR "NP-complete" 2024 OR 2025 OR 2026` -> only bicolored-$P_4$ star coloring (`arXiv:2606.25168`, `arXiv:2008.09415`), orthogonal.

## Uncovered Scope

- OpenAlex / Semantic Scholar APIs not re-queried (rate-limited/budgeted); paywalled full texts of `10.1016/j.dam.2019.02.039` and `10.1016/j.procs.2023.08.251` not read directly (titles/abstracts checked at Gate 2; zero new citers added since 2023).
- Note: `1337isnot1337/solved-conjectures` PRs/issues checked via `gh search issues`; no live X/Twitter access beyond web search snippets.
