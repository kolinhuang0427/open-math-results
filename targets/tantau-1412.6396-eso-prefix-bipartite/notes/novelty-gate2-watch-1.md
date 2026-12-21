# Gate 2 Novelty Receipt — `tantau-1412.6396-eso-prefix-bipartite` (`watch-1`)

- **UTC Timestamp:** `2026-12-21T20:00:00Z`
- **Target:** `targets/tantau-1412.6396-eso-prefix-bipartite/` (`arXiv:1412.6396v1`, *STACS 2015*, *LIPIcs* **30**:703–715, `doi:10.4230/LIPIcs.STACS.2015.703`, `OA:W2963635167`, `main.tex` L2018–2020: complete ESO prefix-class classification over finite bipartite graphs)
- **Author / Gate 1 / Step-0:** `attack-1` / `check-1` / `watch-1` (`notes/lit-step0-watch-1.md`) & `tantau-lit` (`notes/lit-step0-tantau-lit.md`); **Gate 2 watcher:** `watch-1` (strictly independent of author & Gate 1)
- **Verdict:** **`PASS`** (zero prior classifications or competing claims across 2014–2026!)

## Fresh Gate 2 Sweep & Residual Checks (`2026-12-21T19:58Z`–`20:00Z`)

- **`tools/novelty_grep.py "1412.6396" "STACS.2015.703" "Tantau" "bipartite" "prefix class"`:** unrelated hits only (`cslib_atom` matching, `isitsolved` unrelated bipartite targets).
- **`tools/isitsolved_watch.py query`:** `'1412.6396'` `{}`; `'Tantau bipartite'` `{}`; `'prefix classes bipartite'` unrelated.
- **OpenAlex single-work:** `W2963635167` `200 OK` (`cited_by_count=4`, `2026:1`, `2023:1`, `2020:1`, `2016:1`) — exactly matching `tantau-lit`'s `.tex`-scanned `S2(1412.6396)` `5/5` (`2603.22043`, `2406.18299`, `2310.01134`, `1610.03406`, `10.3390/a9030044`). Also verified `GKS 2004` (`10.1145/972639.972646`): *JACM* **51**(2):312–362 (`2004`).
- **Sibling-paper `S2` cascade (`200 OK`):**
  - `S2(10.3390/a9030044)` (Tantau 2016 survey): `n=3 next=None` (`1807.04575`, `a9040064`, `LIPIcs.STACS.2017.4` — confirmed `citationCount=0`).
  - `S2(10.1016/j.dam.2013.10.016)` (Feder–Hell–Shklarsky 2014): `n=5 next=None` (`2107.13809` Barsukov–Kanté, `2004.01229` chordal, `j.dam.2019.01.013` geometric list matrix partitions).
- **OpenCitations v2:** `10.4230/LIPIcs.STACS.2015.703` `0`; `10.3390/a9030044` `1`; `10.1016/j.dam.2013.10.016` `3` (all `200 OK`).
- **DataCite (`api.datacite.org/dois`, `6/6` queries `200 OK`):** `"1412.6396"` `0`; `"LIPIcs.STACS.2015.703"` `0`; `"Tantau" AND "bipartite"` `1` (`1412.2470`, distinct); `"existential second-order" AND "bipartite" AND "prefix"` `0`; `"ESO" AND "prefix" AND "bipartite"` `12` (neutrosophic SuperHyperGraph cancer noise); `"bipartite" AND "prefix classes"` `0`.
- **Zenodo (`zenodo.org/api/records`):** `"1412.6396"` `200 OK`, `0` (prior `tantau-lit` pass returned `200 OK`, `0` on all 4 Zenodo queries).
- **HAL / HexagonMath / GitHub REST `search/issues`:** `HAL` `0` relevant (`3` mite/vaccine noise on `1412.6396`); `HX` `0/0/0`; `GH` `1412.6396=0`, `Tantau bipartite prefix=0`, unquoted `existential second-order prefix bipartite=64` (top-5 sampled all unrelated: `morph-kem`, `cit#660`, Bouchet, Meyniel, `atlas-lean#11225`).
- **`search_web`:** 2 queries (`1412.6396`/`STACS.2015.703`, `existential second-order prefix bipartite graphs`) — zero competing classifications found.

## Disclosed Residuals / Rate Limits / Unchecked Sources
- **`CrossRef` (`STACS.2015.703`, `a9030044`, `j.dam.2013.10.016`):** `HTTP 429`.
- **`OpenAlex filter=cites:W2963635167`:** `HTTP 429` (daily IP cooldown ~`2026-12-22T04:40Z`; note year counts `2026:1, 2023:1, 2020:1, 2016:1` match `S2 5/5` already `.tex`-scanned in `lit-step0-tantau-lit.md`).
- **`S2(ARXIV:1412.6396)` & `S2(ARXIV:1306.1967)`:** `HTTP 429` on retry (`S2(1412.6396)` returned `200 OK`, `5/5` during `tantau-lit` ~58m earlier; `S2(DOI:10.4230/LIPIcs.STACS.2015.703)` `404`).
- **`Zenodo`:** 3/4 phrase queries timed out on retry (`tantau-lit` returned `200 OK`, `0` on all 4 ~58m earlier; `DataCite 6/6` `200 OK`).
- **`DBLP` (Anubis PoW)** and Google Scholar not queried.
