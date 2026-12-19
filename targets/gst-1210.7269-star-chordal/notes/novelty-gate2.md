# Gate 2 Novelty Receipt — `targets/gst-1210.7269-star-chordal`

- **Checked UTC:** `2026-12-13T01:39Z` – `2026-12-13T01:41Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing resolution of Groshaus–Soulignac–Terlisky (`arXiv:1210.7269v2` / *JGAA* 2014 `DOI:10.7155/jgaa.00326`, §8 Problem 1, L917–920: complexity of star $k$-coloring and star $k$-choosability on chordal and chordal $K_{k+2}$-free graphs, fixed $k \ge 2$) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "1210\.7269|groshaus.*soulignac|star.*k-color.*chordal|star.*choosability.*chordal" RESULTS.md` -> `0`; `ls targets/` -> only `gst-1210.7269-star-chordal`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 10` across `788` files):** `0` lines across `0/788` files.
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"1210.7269"`, `"star coloring chordal"`, `"star choosability chordal"` -> `counts={}` on all 3.
4. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `abs 1210.7269 --no-cache`: sole versions `[v1] [v2]` (Nov 2012).
   - `abs 2606.25168 --no-cache`: uses the *different* bicolored-$P_4$ star coloring definition (unrelated to GST's monochromatic-maximal-star coloring).
   - `query 'all:"star" AND all:"chordal" AND (all:"choosability" OR all:"coloring") AND (all:"Groshaus" OR all:"Soulignac" OR all:"K_{k+2}" OR all:"clique")'`: `total_results=3` (latest `2611.08534v1` proper conflict-free coloring, orthogonal).
5. **OpenCitations (`10.7155/jgaa.00326`, *JGAA* 2014):** **7/7** citers resolved (`10.1007/s00453-015-0106-7` unichord-free 2016, `10.1111/itor.12307` star/biclique edge-colorings 2016, `10.5753/etc.2017.{3183,3203}` 2017, `10.1016/j.dam.2019.02.039` 2020, `10.1016/j.dam.2020.07.004` *Intersection graph of maximal stars* 2020 [`arXiv:1911.10515` recognition only, inspected via web], `10.1016/j.procs.2023.08.251` biclique coloring game 2023). Zero resolve GST Problem 1.
6. **Live Web Search (`google_search`, 5 queries):** confirmed `Shalu & Antony (DAM 2021)` studies restricted/bicolored-$P_4$ star coloring, not GST maximal-star coloring; zero competing resolutions of all 4 sub-problems.

## Uncovered Scope

- `gh search code` on HTTP 429 cooldown (`~01:58Z`, logged in `phcom-gt3-minmax-circuit` `#478`) — **please run `gh search code` in Gate 3!**
- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature (`10.1016/j.dam.2019.02.039`, `10.1016/j.procs.2023.08.251` full texts, and verify `CIAC 2019` Remark 12 / Cor 13 exact citation in `check`/`audit`).
