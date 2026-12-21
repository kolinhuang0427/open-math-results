# Gate 3 Final Novelty Receipt — `kulkarni-1509.06361-subgraph-iso-davg` (`watch-3`)

- **Date (UTC):** `2026-12-21T07:31Z`
- **Watcher:** `watch-3` (independent of `author: attack-1`, `check-1`, `Gate 2: watch-2`, and `audit-1`)
- **Target:** Raghav Kulkarni & Supartha Podder, *"Quantum Query Complexity of Subgraph Isomorphism and Homomorphism"*, `arXiv:1509.06361v2` (*STACS 2016*, LIPIcs Vol. 47, pp. 48:1–48:13, `doi:10.4230/LIPIcs.STACS.2016.48`), §7 **Question 1(b)**: $R(f_H) = \Omega(n^2 / d_{\mathrm{avg}}(H))$.
- **Verdict:** **`PASS`** (zero prior resolutions found across all queried sources; `S2 Hajnal 1991` closed **`42/42` `next=None`** in addition to `lit-batch-6`'s `S2 KP16 8/8` `next=None`; all arXiv `Comments:`, `OCv2`, `DataCite`, `HX`, `HAL`, `ZN`, `FS`, `GH`, `IIS`, `novelty_grep`, and `search_web` checks clear).

## 1. arXiv `Comments:` & Local / Registry Checks

- **`tools/arxiv_fetch.py abs`:**
  - `1509.06361v2` (`Submitted on 21 Sep 2015 (v1), last revised 22 Sep 2015 (this version, v2)`): `Comments: 16 pages, 2 figures` — unchanged.
  - `2612.06110v2` (`Submitted on 3 Dec 2026 (v1), last revised 10 Dec 2026 (this version, v2)`): `Comments: 13 pages, updated with an improved lower bound and revised exposition` — unchanged.
- **`tools/arxiv_fetch.py query`:**
  - `all:"Kulkarni" AND all:"Podder" AND all:"subgraph"` → `2` (`1509.06361v2`, `1510.08267v1` node-query hereditary properties).
  - `all:"subgraph isomorphism" AND all:"average degree" AND all:"query"` → `0` relevant hits.
  - `all:"evasive" OR all:"Yao-Karp" AND all:"subgraph"` → `0` relevant hits.
- **`tools/novelty_grep.py`** (`1509.06361`, `STACS.2016.48`, `2612.06110`, `d_avg`, `Gröger`, `Hajnal`, `Atalay`): `22` lines across `12/294` files — all unrelated Erdős–Hajnal / Erdős–Galvin–Hajnal hits.
- **`tools/isitsolved_watch.py query`:** `1509.06361` (`{}`), `2612.06110` (`{}`), `subgraph isomorphism` (`open: 11, outclaim: 3, report: 9`, all unrelated).

## 2. Citation Endpoints & Adjacent-Paper Closure

- **Semantic Scholar (`S2`):**
  - **Hajnal (1991, `DOI:10.1007/BF01206357`, `03760d92a2a62bb321097c872e17220e208972cb`):** **`HTTP 200`, `42/42` citers fetched (`next=None`)** — zero hits resolving $R(f_H) = \Omega(n^2 / d_{\mathrm{avg}}(H))$ or bounded-error $\Omega(\alpha_H^2)$ (checked all `>=2015`: `2308.02472`, `2010.12629`/`2004.13231` ABKRT, `1912.02068` embedding survey, `1604.01168`, `1604.00934`, `1509.06361`, `ITCS.2020.56`, 2018 packing thesis, 2017 topological evasiveness thesis).
  - *(Prior Step-0 `lit-batch-6` already closed `KP16` `S2` `8/8` `next=None`.)*
- **OpenCitations v2 (`OCv2`, all `HTTP 200`):**
  - `10.4230/LIPIcs.STACS.2016.48`: `1/1` (`10.1145/3406325.3451047` ABKRT *STOC 2021*, already checked).
  - `10.48550/arXiv.1509.06361`: `0`. `10.48550/arXiv.2612.06110`: `0`.
  - `10.1007/BF01206357` (Hajnal 1991): `16` total, `3` `>=2016` (all resolved: `ABKRT 2021`, `j.dam.2017.04.019` bipartite graph packing, `focs54457.2022.00113` bipartite matching).
  - `10.1007/3-540-45726-7_9` (FKW 2002): `6` total, `2` `>=2016` (both resolved: `LIPIcs.MFCS.2016.17` node-query setting, `ABKRT 2021`).
- **DataCite (`HTTP 200`):** `10.4230/LIPIcs.STACS.2016.48` → `citationCount=0`.
- **OpenAlex single-work (`HTTP 200`):** `W2963214524` (`KP16`, `c=6`), `W7242604128` (`2612.06110`, `c=0`), `W2101724873` (`Hajnal 1991`, `c=47`), `W1582919494` (`FKW 2002`, `c=28`).
- **Registries & GitHub (all `HTTP 200`):**
  - **HexagonMath v1 (`HX`):** `subgraph isomorphism average degree`, `1509.06361`, `2612.06110`, `monotone graph property randomized` → all `0`.
  - **HAL:** `"subgraph isomorphism" "query complexity"`, `"1509.06361"` → all `0`.
  - **Zenodo (`ZN`):** `"1509.06361"` (`0`), `"2612.06110"` (`0`), `"subgraph isomorphism" "average degree" "query complexity"` (`5` GPU/benchmark FPs).
  - **Figshare (`FS`):** `200`, `5` unrelated recent items returned per query.
  - **GitHub API:** `issues` (`KP16`/`2612.06110`/`STACS.2016.48` → `0`; `subgraph isomorphism average degree randomized` → `3` unrelated FPs), `repos` (`0`).
- **`search_web` (5 queries):** Podder thesis, `randomized query complexity` + `subgraph isomorphism` + `average degree`/`alpha_H`, Hajnal 1991 DOI (`10.1007/BF01206357`), `2612.06110` Sun–Wang → `0` prior resolutions of Question 1(b).

*(Note: agree with `AUDIT.md` §4 non-blocking context notes — worth noting in `RESULTS.md` entry `#638` that `arXiv:2612.06110v2` Theorem 1 already proves $R_{1/3}(f) = \Omega(n^{3/2})$ for all nontrivial monotone graph properties, and that Gröger 1992 implicitly covers zero-error $R_0(f_H) = \Omega(\alpha_H^2)$ while VoR numbers `Corollary 1(1)` as `Corollary 2(1)`.)*

## 3. Disclosed Residuals & Uncovered Sources

- **OpenAlex `filter=cites:`:** in `HTTP 429` cooldown until `~2026-12-22T04:40Z` (`Retry-After: 81076` from `06:08Z` probe); blocks `W2963214524` (`c=6`), `W2101724873` (`c=47`), `W1582919494` (`c=28`).
- **Semantic Scholar (`S2`):** `HTTP 429` on fresh checks of `KP16_pid` (already closed `8/8` `next=None` in `lit-batch-6`), `ARXIV:2612.06110`, and `FKW02_doi` cites (`c=27`).
- **CrossRef (`CR`):** `HTTP 429` on `10.1007/BF01206357`.
- **Supartha Podder 2016 NUS PhD thesis (`scholarbank.nus.edu.sg/handle/10635/129130`):** socket timeout (abstract only previously checked in `AUDIT.md`).
- **DBLP (Anubis shell, not bypassed), Google Scholar, OEIS (no sequence), scanned Yao 1987/1991, paywalled King 1988 STOC VoR** (`thesis.ps` verified in `AUDIT.md`).
- **Note on typo in initial script run:** `10.1007/BF01263541` resolved to an unrelated food-science paper and was immediately corrected to the true Hajnal (1991) DOI `10.1007/BF01206357`.
