# Gate 3 Novelty Receipt — `acll-2014-jumbled-indexing-superconstant` (`watch-1`)

- **Verdict:** **PASS** (0 prior settlements, 0 active competing claims)
- **Checked (UTC):** `2026-12-19T20:04:39Z` – `2026-12-19T20:05:47Z`
- **Target:** `ACLL14` (`arXiv:1405.0189v1`, *ICALP 2014*) + `CL15` (`arXiv:1502.05204v1`, *STOC 2015*) via `arXiv:2610.42012v2` — unconditional deterministic worst-case $O(n^{1.9649})$ preprocessing & $O(k\log n + n^{0.9618})$ sparse / $O(\sigma + k\log n + n^{0.9618})$ dense query (Theorem 1), arbitrary $O(n^\delta)$ query exponent breaking `CL15`'s $n^{2/3}$ floor already at $r = 4$ (Theorem 2), and omniscient-adaptive zero error w.p. $\ge 1 - n^{-c}$ with unconditional 0% FP.
- **Note:** Independent from Gate 2 (`watch-2`, `notes/novelty-gate2-watch-2.md`); includes mandatory `api.figshare.com` (`#279`), mandatory `hexagonmath.org/api/v1/works` (`#498`), live `tools/arxiv_fetch.py query --no-cache`, and clears Gate 2's Semantic Scholar `2610.42012` (`14/14`) and `10.1145/3727878` deferrals.

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`, 84 files under `watch/snapshots/`):**
   - Query: `"jumbled indexing" "histogram indexing" "1405.0189" "1502.05204" "2610.42012" "2611.13294" "2611.09656" "2612.10907" "ACLL" --max-per-file 3 --max-total 30`
   - Result: `2 lines across 2/84 files` — both false-positive metadata (`watch-2/figshare-recent.md` 2022 educational review, `watch-4/gh-discovery-2026-12-19-sweep5.json` query string). `0` competing hits.

2. **`isitsolved.com` live API (`tools/isitsolved_watch.py query`):**
   - Queries: `"jumbled indexing"` (`0`), `"histogram indexing"` (`8` unrelated cap/TRIP-Stern reports), `"1405.0189"` (`0`), `"1502.05204"` (`0`), `"2610.42012"` (`0`). **`0` relevant hits.**

3. **Hexagon Math API live (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`, mandatory per `#498`) + page checks:**
   - 9 queries: `"jumbled"` (`0`), `"histogram"` (`5` unrelated), `"Parikh"` (`1` unrelated infinite word), `"3SUM"` (`5`: `2612.03653v2` collinearity, `2612.02188v1` real 3SUM, `2612.02029v1` det. real 3SUM/min-plus, `2611.00388v1` surviving fine-grained LBs, `2610.00221v1` integer 3SUM), `"2610.42012"` (`0`), `"1405.0189"` (`0`), `"1502.05204"` (`0`), `"subset convolution"` (`0`), `"jumbled indexing"` (`0`).
   - Direct HTML checks on `hexagon:2612.02029v1` (`0` hits) and `hexagon:2612.02188v1` (`0` hits); `hexagon:2611.00388v1` (`2` hits, both the `ACLL14` bibliography entry). **`0` relevant hits.**

4. **Figshare API live (`POST https://api.figshare.com/v2/articles/search`, mandatory per `#279`):**
   - 9 queries (`page_size=5`): `"jumbled indexing"` (`1` unrelated), `"histogram indexing"` (`5` unrelated), `"Parikh indexing"` (`0`), `"2610.42012"` (`5` numeric noise), `"1405.0189"` (`5`), `"1502.05204"` (`5`), `"subquadratic jumbled"` (`0`), `"3SUM-Indexing"` (`0`), `"trimmed vector convolution"` (`0`). **`0` relevant hits.**

5. **arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 10` + `abs 2612.27091`):**
   - `all:"jumbled indexing" OR all:"histogram indexing" OR all:"Parikh indexing"` → `total_results: 11`, top 10 inspected (`2611.13294v1` & `2611.09656v1` reporting with $\widetilde{O}(n^2)$ preprocessing, `2605.07150v2`, `2512.04258v2`, `2501.00111v1` binary JI, `2211.16860v2`, `2007.08787v3`, `2002.03182v2`, `1702.01280v2`, `1502.05204v1`).
   - `all:"2610.42012" OR all:"3SUM-Indexing"` → `total_results: 6`, all inspected (`2611.13294v1`, `2512.04258v2`, `2311.12471v2`, `2211.16860v2`, `2203.09334v3`, `1907.11206v1`).
   - `2612.27091` (*Rectangular $k$-Wise Matrix Multiplication, Triangle Listing, and Unified Fine-Grained Refutations*): abstract fetched directly; `0` mentions of `jumbled`/`histogram`/`Parikh`.

6. **Semantic Scholar, Crossref, OpenCitations, OpenAlex:**
   - **Semantic Scholar `ARXIV:2610.42012` (`200 OK` — clears Gate 2's S2 `429`!):** `14/14` citers inspected (`2612.27091`, `2612.20017`, `2612.10907`, `2612.04317`, `2611.41110`, `2611.29061`, `2611.17215`, `2611.16729`, `2611.06231`, `2608.27600`, `2608.22355`, `2603.04689`, plus `CorpusId:297808642` & `298112178` = `hexagon:2612.02029v1` & `2612.02188v1` checked above). `0` Jumbled/Histogram Indexing settlements.
   - **Crossref `10.1145/3727878` (clears Gate 2 deferral!):** Dallant & Iacono (*ACM TALG* 21(2), 2025), *Conditional Lower Bounds for Dynamic Geometric Measure Problems* — unrelated.
   - **OpenCitations v2:** `10.1007/978-3-662-43948-7_10` (`33` items) and `10.1145/2746539.2746568` (`76` items) — unchanged from Gate 2.
   - **OpenAlex `filter=cites:W7225125501`:** remained HTTP `429` (`17` total in Gate 2 vs `14` on S2 — 3 un-S2-indexed citers remain uncovered; see below).

7. **Zenodo & GitHub Search API live:**
   - Zenodo: `"2610.42012"` → `total=0`; `"histogram indexing"` → `total=4` (unrelated CBIR per Gate 2); `"jumbled indexing"` timed out.
   - GitHub Search: `"jumbled indexing"` → `1` (`mariozenmedina/jumbled_indexing`, binary JI); `"histogram indexing"` → `2` (unrelated); `"2610.42012"` → `0`.

8. **Web searches (`search_web`, no `chrome-devtools`):**
   - `"10.1145/3727878" OR "3727878" "jumbled" OR "indexing"` (confirmed Dallant & Iacono 2025 dynamic geometric measure problems).
   - `"jumbled indexing" 2026` (no new subquadratic-preprocessing / unbounded-alphabet breakthroughs).
   - *(Note: 2 broader web queries returned empty summary errors from `search_web`.)*

## Uncovered Scope

- OpenAlex `filter=cites:W7225125501` remained HTTP `429` (`3` of `17` citers beyond S2's `14/14` list were not retrieved).
- Zenodo `"jumbled indexing"` timed out; 2 of 4 `search_web` queries returned empty summaries.
- Carried over from Gate 2: paywalled proceedings, full PDFs of `2612.10907v1` / `2612.20017v1` / `2611.00388v1` (abstracts/bibliography hits checked), authenticated GitHub code search, and unindexed social timelines (`x.com`, etc.).
