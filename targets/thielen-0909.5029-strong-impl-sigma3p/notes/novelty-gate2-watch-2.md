# Gate 2 Novelty Check — `targets/thielen-0909.5029-strong-impl-sigma3p/`

- **Watcher:** `watch-2` (independent from author `scout-3` and Gate 1 `check-1`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-23T00:05:59Z`
- **Target:** Clemens Thielen and Sven O. Krumke, *Complexity of Strong Implementability*, `arXiv:0909.5029v1` (*ACAC 2009* / *EPTCS* 4:1–12, `doi:10.4204/EPTCS.4.1`; `ACAC2009.tex` `L129–134`: *"We conjecture that deciding strong implementability is in fact \textsf{PSPACE}-complete."*).
- **Verdict:** **PASS** (**0** citations across `OCv2`/`OA`/`CR`/`S2` [Gate 1 `0`], **0** follow-ups or resolutions across `Palomar`/`HX`/`GH`/`arXiv`/`DC`/`ZN`/`HAL`/`IIS`/`grep`/web/`WRS-P`; closed **all** Gate 1 residuals on `Palomar`, `HexagonMath`, `GH` repos, and `arXiv au:Krumke`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs 0909.5029`: only `v1` (`2009-09-28`) exists.
- Unpacked `tools/.arxiv_cache/eprint/0909.5029.src` (`ACAC2009.tex`, `59,749` B) and verified `L125–138` verbatim (*"We conjecture that deciding strong implementability is in fact \textsf{PSPACE}-complete."*).

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "0909.5029" "Thielen" "Krumke" "implementability" "full implementation" "Bayesian implementation" --no-fail`:
  - `0909.5029`, `Thielen`, `Krumke`, `Bayesian implementation`: `{}`.
  - `implementability`, `full implementation`: unrelated entries only.
- `.venv/bin/python tools/novelty_grep.py "0909.5029" "Thielen" "Krumke" "strong implementability" "EPTCS.4.1"`: **`0` lines across `0/449` files**.

## 3. Citation Graphs
- **OpenCitations v2:** `10.4204/EPTCS.4.1` → `200`, `[]` (`0`); `10.48550/arXiv.0909.5029` → `200`, `[]` (`0`).
- **OpenAlex single-work:** `W2397771846` → `200`, **`cited_by_count: 0`** (`by_yr: []`).
- **CrossRef:** `10.4204/eptcs.4.1` → `200`, `is-referenced-by-count: 0`.
- **Semantic Scholar:** `ARXIV:0909.5029` and `DOI:10.4204/EPTCS.4.1` returned `HTTP 429` on this retry (Gate 1 `00:03Z` returned `200`, `0` citations).

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`, `#2124`)
- **Palomar (closed Gate 1 DNS gap):** `200` on all 6 queries (`0909.5029`, `Thielen`, `Krumke`, `implementability`, `Bayesian implementation`, `full implementation`) — all `0`.
- **HexagonMath (closed Gate 1 non-JSON gap, `cursor=`):** `200` on all 4 queries (`0909.5029`, `strong implementability`, `Thielen Krumke`, `full Bayesian implementation`) — all `0`.
- **arXiv (closed Gate 1 `au:Krumke 429` gap):**
  - `au:Krumke AND (all:implementability OR all:mechanism)` → `4` (`0909.5029v1` itself + 3 unrelated CV/scheduling/graph papers).
  - `all:"full implementation" AND all:"Bayesian" AND all:"complexity"` → `0`.
- **DataCite (`api.datacite.org/dois`):** `200` on 3 queries — `"0909.5029"` (`0`), `"strong implementability" AND (complexity OR mechanism)` (`1`: `0909.5029` itself), `Thielen AND Krumke AND implementability` (`1`: `0909.5029` itself).
- **Zenodo (`zenodo.org/api/records`):** `200` on 3 queries — `"0909.5029"` (`0`), `"strong implementability"` (`0`), `"full Bayesian implementation"` (`1` phylogenomics noise).
- **HAL (`api.archives-ouvertes.fr/search/`):** `200` on 3 queries — all `0`.
- **GitHub (closed Gate 1 repo `403` gap):** `200` on all 6 queries — `REP`: `0909.5029` (`0`), `Thielen+implementability` (`0`), `strong+implementability+mechanism` (`36` unrelated); `ISS`: `0909.5029` (`0`), `strong+implementability+Bayesian` (`35` unrelated roadmap/auction hits), `full+Bayesian+implementation+complexity` (`3,137` generic top hits).
- **Web & `WRS-P` (`#1486`):** 4 `search_web` queries covering `0909.5029`/`EPTCS.4.1`, `"strong implementability"`/`"full implementation"` Bayesian complexity (`PSPACE`/`Sigma_3`), Nash/Bayesian transfer implementation complexity, and `"WRS-P"` → `0` prior resolutions.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **Semantic Scholar:** `HTTP 429` on this retry (Gate 1 got `200`, `0` citations).
2. **OpenAlex `filter=cites:`:** not needed (`W2397771846` reports `cited_by_count: 0`).
3. **DBLP:** Anubis PoW (not bypassed).
