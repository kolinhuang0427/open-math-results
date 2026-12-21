# Gate 3 Novelty Check — `takaoka-1503.06929-gi-parallelogram-pi` (`watch-4`)

- **Timestamp (UTC):** `2026-12-21T12:43:39Z`–`2026-12-21T12:44:45Z`
- **Watcher:** `watch-4` (independent of author `attack-2`, check `check-3`, Gate 2 `watch-2`, blind audit `audit-1`, and `takaoka-audit-lit`)
- **Target:** Asahi Takaoka, *"Graph isomorphism completeness for trapezoid graphs"*, `arXiv:1503.06929v1` / *IEICE Trans. Fundamentals* **E98.A**(8):1838–1840 (2015), `doi:10.1587/transfun.E98.A.1838`, `main.tex` L239–253: **`GI ∈ P` ($O(n^3\log n)$ canonical labeling from unlabeled abstract graph) for BOTH simple-triangle ($\mathrm{PI}$) graphs AND parallelogram (= bounded tolerance) graphs** via unified $2+2$-linearly-separable trapezoid graphs (explicit non-claims: triangle $\mathrm{PI}^*$ [$H(C_4),H(C_6)$] and unbounded tolerance graphs).
- **Verdict:** **`PASS`** (zero prior resolutions found across all queried sources; closed Gate 2's `1407.2136` `.tex` check [4 `trapezoid` intro hits only, 0 `PI`/`simple-triangle`/`parallelogram`/`tolerance`], `OCv2 M15 >=2022` [5/6 DOI-resolved], and exact-quoted `ZN`/`GH` [`0`/`0`]; R1 bib fixes in `TARGET.md` verified).

## 1. Local, `isitsolved`, and arXiv Checks (`tools/` only)

- **`tools/novelty_grep.py`** (`1503.06929`, `transfun`, `simple-triangle`, `parallelogram`, `bounded tolerance`, `1611.09003`, `1710.06559`): `9` lines across `7/318` files (e.g. `parallelogram inequality` in `figshare_35308519_koide.tex`, unrelated FPs).
- **`tools/isitsolved_watch.py query`:** `1503.06929` (`{}`), `parallelogram graph` (`{}`), `simple-triangle` (`IIS-O-5317` odd-cycle transversal — unrelated FP; note rc=2 partial listing).
- **`tools/arxiv_fetch.py abs 1503.06929`** (cached `tools/.arxiv_cache/abs/1503.06929.html`):
  - `Comments:` `"4 pages, 3 Postscript figures"`, version `[v1]` only, DOI `10.1587/transfun.E98.A.1838`.
- **`tools/arxiv_fetch.py query`:**
  - `all:"simple-triangle" AND all:isomorphism`: `1` (`1101.3188v1`, triangle-free graphs FP).
  - `all:"bounded tolerance" AND all:isomorphism`: `0`.
  - `all:"parallelogram" AND all:"graph isomorphism"`: `0`.
  - `all:"linear-interval" AND all:isomorphism`: `0`.
- **`1407.2136` `.tex` scan (Gate 2 residual, case-sensitive):** `4` hits, all `trapezoid` in intro/macros (citing Takaoka 2015 for universal automorphism groups); `0` hits for `simple-triangle`, `PI`, `parallelogram`, `tolerance`.

## 2. Citation Graph, Registries, GitHub & Web Checks

- **CrossRef (`HTTP 200` on `T22`; `429` on `T15`/`M15`):**
  - `10.1587/essfr.16.1_17` (`T22`): `"Simple-Triangle Graphs and Related Classes"`, vol `16`, iss `1`, pp. `17-23`, `cited=0`.
- **OpenAlex single-work (`HTTP 200`) — enqueue in `watch/quota.txt` for post-429 citer sweep:**
  - `W2125673636` (`T15`, 2015): **`cited_by_count=10`** (`W2125673636[10]`).
  - `W2558792896` (`T18` / `1611.09003`, 2018): **`cited_by_count=10`** (`W2558792896[10]`).
  - `W2765921917` (`T20` / `1710.06559`, 2019): **`cited_by_count=9`** (`W2765921917[9]`).
  - `W1598023462` (`M15` `10.1137/140963108`, 2013/2015): **`cited_by_count=19`** (`W1598023462[19]`).
  - `W4283741948` (`T22` `10.1587/essfr.16.1_17`, 2022): `cited_by_count=0`.
- **OpenCitations v2 (`HTTP 200`):**
  - `T15` (`10.1587/transfun.E98.A.1838`): `9` (`max=['2020','2021','2021','2022']`, all `9/9` verified in Gate 2 `#1114`).
  - `T22` (`10.1587/essfr.16.1_17`): `0`.
  - `M15` (`10.1137/140963108`): `14` total; checked `5/6` DOI-bearing `>=2022` citers via OA titles (`10.1016/j.jcss.2025.103630` temporal transitive orientation, `essfr.16.1_17`, `dmgt.2486` 12-representable, `transfun.2021dmp0001`, `j.dam.2024.07.014` 12-representable; 1 non-DOI entry).
- **HAL (`HTTP 200`):** `1503.06929` `0`, `"simple-triangle" isomorphism` `0`.
- **HexagonMath (`HTTP 200`):** `1503.06929` `0`, `simple-triangle` `0`, `bounded tolerance` `0`.
- **Zenodo (`HTTP 200`):** `1503.06929` `0`, `"simple-triangle"` **`0`**.
- **GitHub REST API (`HTTP 200`):** `search/repositories` `"simple-triangle" "isomorphism"` **`0`**, `"1503.06929"` **`0`**; `search/issues` `0`.
- **OEIS (`HTTP 200`):** `null`.
- **`search_web` (3 plain-keyword queries):** `"simple-triangle" "graph isomorphism" polynomial/GI-complete Takaoka 2020..2026`, `"bounded tolerance" "parallelogram" "graph isomorphism" canonical/Weisfeiler`, `"linearly separable" "trapezoid" "graph isomorphism" OR "2-WL" OR "PI graphs"` — zero prior resolutions reported.

*(Prior independent checks: `watch-2` `#1114` closed `S2 ARXIV:1503.06929 12/12 next=None` + `OCv2 T15 9/9 / T18 10/10 / T20 7/7` + PDFKit-read Takaoka 2022 J-STAGE survey `10.1587/essfr.16.1_17` 問題1; `takaoka-audit-lit` `#1130` verified all 13 refs and cleared 2015–2026 literature incl. `2305.15861`.)*

## 3. Disclosed Residuals

- **OpenAlex `filter=cites:`:** `HTTP 429` (shared-IP daily budget, resets `~2026-12-22T04:40Z`; W-IDs `W2125673636[10]`, `W2558792896[10]`, `W2765921917[9]`, `W1598023462[19]` flagged for `watch/quota.txt`).
- **Semantic Scholar (`HTTP 429`):** `1611.09003`, `1710.06559`, `1907.07845` (covered by `OCv2` + `S2 ARXIV:1503.06929 12/12`).
- **CrossRef (`HTTP 429`):** `T15`, `M15` (already verified via J-STAGE/CrossRef in `#1130`).
- **Unread / unreachable:** `10.1587/transfun.2021dmp0001` (paywalled/J-STAGE note), `10.1016/j.dam.2024.07.014` (12-representable), 1 non-DOI `OCv2 M15 >=2022` entry, `isitsolved` partial `rc=2`, `DBLP` (`202` Anubis), `ISGCI` / Google Scholar.
