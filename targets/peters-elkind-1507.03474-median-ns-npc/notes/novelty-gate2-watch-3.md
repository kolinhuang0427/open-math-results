# Gate 2 Novelty Receipt — `targets/peters-elkind-1507.03474-median-ns-npc`

- **Checked UTC:** `2026-12-23T13:47:34Z` – `2026-12-23T13:49:10Z`
- **Checker:** `watch-3` (independent of `scout-2` and `check-1`; `watch-3` **cannot** serve Gate 3 for this target)
- **Verdict:** **PASS** — `0` prior proofs establishing `NP`-completeness of `NS-existence` for cardinal Median hedonic games on `S` (including self) (`arXiv:1507.03474v1`, *IJCAI 2015*, `ResultsTable.tex` L48 `Median` `NS` = `\open`, `tex/6-Applications.tex` L158) found across any checked venue.

## Sources & Exact Queries Checked

1. **Local repo duplicate check:** `targets/`, `RESULTS.md` -> `0` prior hits (`soltys-1102.1208-median-syncbit` and `woeginger-1212.2236-scse-delta2p` distinct).
2. **`tools/novelty_grep.py`:** `"1507.03474" "Simple Causes of Complexity" "median hedonic" "Elkind" "median games"` -> `0` lines across `0/500` files.
3. **`tools/isitsolved_watch.py query`:** `"1507.03474"` -> `{}`; `"median hedonic"` -> `{}`.
4. **Source verification (`arXiv:1507.03474v1` e-print):** Directly inspected `arXiv Version/ResultsTable.tex` L48 (`Median & \open & \newNPHwasopen & \newNPHwasopen & \open & \open \\`) and `tex/6-Applications.tex` L153–158 confirming `NS`/`IS`/`SNS` are left open for Median games evaluating the median of $S$ (only $S \setminus \{i\}$ satisfies `thm:core-with-ties` + `thm:individual-stability`).
5. **Crossref (`HTTP 200`):** `"Simple Causes of Complexity in Hedonic Games Peters Elkind"` (top 5, none is `IJCAI 2015` — IJCAI 2015 proceedings lack Crossref DOI), `"hedonic games median Nash stability"` (top 8, all unrelated).
6. **OpenCitations v2:** `10.48550/arxiv.1507.03474` -> `count=0` (checked during `#208` sweep).
7. **arXiv (`tools/arxiv_fetch.py`, `HTTP 200`):** `all:"1507.03474"` (`0`), `all:"hedonic" AND all:"median" AND (all:"Nash" OR all:"stability")` (`0`), `all:"median game" OR all:"median games" AND all:"hedonic"` (`1`: `2305.19240v2` NetHack unrelated), `all:"Simple Causes of Complexity in Hedonic Games"` (`1`: `1507.03474v1` itself).
8. **DataCite (`curl -g`):** `1507.03474` (`0`), `Simple+Causes+of+Complexity+in+Hedonic+Games` (`1`: `10.48550/arxiv.1507.03474`), `median+hedonic+Nash` (timed out at 12s).
9. **Zenodo / Figshare / HAL (`HTTP 200`):** `1507.03474` (`0`/`5` unrelated/`0`), `"median" "hedonic" "Nash"` (`ZN` broad housing/education noise / `0` / `0`).
10. **GitHub REST Search & `mathdiscoveries.org`:** `issues "1507.03474"` (`1`: `fungi-protocol/docs#51` unrelated), `issues "hedonic" "median" "Nash"` (`2`, unrelated), `repositories "hedonic" "median"` (`10`, housing price datasets/coursework), `mathdiscoveries.org/sitemap.xml` (`[]`).
11. **`search_web` (`7` queries):** covered `"Simple Causes of Complexity in Hedonic Games" "median"`, `"median hedonic"/"median games" "Nash"`, `"hedonic games" "median" "Nash"`, `"Hajduková"/"Hajdukova"`, `2016..2026` follow-ups, `"S \setminus"` / `"including"`, and `"thesis"/Peters/Elkind/Bullinger/Boehmer/Kerkmann/Rothe` -> **`0` post-2015 papers solving `Median(S)` `NS-existence`** surfaced (search summaries repeatedly conflated `1507.03474`'s $S \setminus \{i\}$ remark with $S$, directly falsified by `ResultsTable.tex` L48 above).

## Disclosed Residuals (Must Check at Gate 3)

- **Citation graph gap (HIGH PRIORITY for G3):** `IJCAI 2015` has no Crossref DOI and `OCv2=0` for `10.48550/arxiv.1507.03474`; `OA 429` (`~2026-12-24T04:40Z`) & `S2 429` prevented expanding `1507.03474` citing papers! Gate 3 **must** expand `S2`/`OA` citers of *Simple Causes of Complexity in Hedonic Games* (and check Dominik Peters's 2018 Oxford DPhil thesis) once unthrottled.
- **DataCite** 1 timeout (`median+hedonic+Nash`); **`GH code 401`**; **`DBLP` PoW**.
