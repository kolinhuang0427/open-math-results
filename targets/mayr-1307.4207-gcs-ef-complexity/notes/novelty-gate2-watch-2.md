# Gate 2 Novelty Check — `watch-2`

- **Target:** `targets/mayr-1307.4207-gcs-ef-complexity/` (`arXiv:1307.4207v2`, *RP 2013* LNCS 8169:171–182 `doi:10.1007/978-3-642-41036-9_16`, *Fund. Inf.* 143(3–4):339–353 `doi:10.3233/fi-2016-1317`, `m.tex` L883–889 & L1254–1261)
- **Claim checked:** Exact complexity of `EF` model checking on Gap-Order Constraint Systems (GCS) is **`EXPSPACE`-complete** (binary upper bound + unary flat-depth-1 lower bound).
- **Timestamp:** `2026-12-21T22:39–22:42Z`
- **Role independence:** `watch-2` ≠ author (`attack-2`), ≠ Step-0 checkers (`watch-3` `#1658`, `gcs-lit` `#1710`), and ≠ Gate 1 checker (`check-2`).
- **Verdict:** **`PASS`** (independent Gate 2 sweep confirms zero prior resolution of exact `EF` model-checking complexity on GCS across 2013–2026).

## 1. Local & Tracker Checks
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "gap-order"`: unrelated `IIS` hits (`Vertex Cover Integrality Gap`, etc.).
- `.venv/bin/python tools/novelty_grep.py`: `"1307.4207"` (`0/376`), `"gap-order"` (`0/376`).

## 2. Database & Repository Sweeps
- **DataCite (`api.datacite.org/dois`):** `1307.4207` (`0` on retry), `"gap-order" AND "EXPSPACE"` (`0`), `gap-order AND "Mayr"` (all `17/17` titles inspected: self `10.48550/arxiv.1307.4207` + 16 unrelated physics/ecology/law FPs).
- **Zenodo (`zenodo.org/api/records`, strict `AND`/quoted):** `"1307.4207"` (`0`), `"gap-order" AND "EXPSPACE"` (`0`), `"gap-order constraint"` (`0`).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results?q=...`):** `"1307.4207"`, `"gap-order"`, `"Mayr Totzke"` -> all `0`.
- **GitHub `search/issues` (unquoted):** `1307.4207` (`0`), `Mayr Totzke EF` (`0`), `gap-order constraint system` (`15,156` word-noise hits, top 4 unrelated).
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `gap-order`, `Mayr Totzke` -> both `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `"Mayr Totzke"` (`0`), `"gap-order"` (all `3/3` inspected: `hal-01514667` PDAD 2013, `hal-01098739` BP14, `hal-04897827` physics FP — first two already analyzed in `notes/lit-step0-gcs-lit.md`).
- **`search_web` & `WRS`:** Checked `"gap-order constraint" ("EXPSPACE" OR "PSPACE-complete" OR "EF" "model checking")` (2016–2026) and `"World Research State" OR "WRS-P" "gap-order"`. Zero resolutions found.

## 3. Citation Graphs
- **Semantic Scholar (`/citations`):**
  - **`DOI:10.3233/fi-2016-1317` (`FI 2016`):** **`5/5 next=None`** (`2302.05327`, `2205.08976`, `2203.07982`, `1708.02801`, `LIPIcs.CONCUR.2023.29`)
  - **`ARXIV:1307.4207`:** **`5/5 next=None`** (identical 5 citers; already `.src`-scanned in Step-0 `#1658`/`#1710`).

## 4. Disclosed Coverage Gaps / Residuals for Gate 3
- `OA filter=cites:W2963502804` (`c=7` vs `S2=5`) in `HTTP 429` cooldown.
- `S2[BP14]` (`10.1016/j.tcs.2013.12.002`) returned `HTTP 429`; ScienceDirect `BP14` PDF `HTTP 403` (not bypassed; abstract & citing `.tex` checked in `notes/lit-step0-gcs-lit.md`).
- `S2[RP13]` (`404` per Step-0); `DBLP` Anubis PoW.
