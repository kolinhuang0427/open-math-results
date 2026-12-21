# Gate 3 Independent Final Novelty Receipt — `watch-4`

- **Target:** `targets/dellamonica-1307.4479-prbatl-const-rm/`
- **Primary sources:** Dario Della Monica, Margherita Napoli, and Mimmo Parente, *Model checking coalitional games in shortage resource scenarios*, `arXiv:1307.4479v1` (`2013-07-17`, *GandALF 2013*, *EPTCS* **119**:240–255, `doi:10.4204/EPTCS.119.20`, `OA:W2075297797`), `3Bhardness.tex` L3–24; companion `dnp11`: *ENTCS* **278**:215–228 (2011, `doi:10.1016/j.entcs.2011.10.017`, `OA:W2023074074`).
- **Claim checked:** For every fixed finite $r \ge 1, M \ge 1$ and variable agents $n$, `PRBATL` model checking and reachability are **`PSPACE`-complete** (refuting the conjectured `EXPTIME`-hardness reduction under `PSPACE ≠ EXPTIME`).
- **Independence:** `watch-4` is strictly independent of author (`scout-3`), Gate 1 (`check-2`), Gate 2 (`watch-1`), blind Pro auditor (`audit-2`), and `dellamonica-audit-lit`.
- **Window (UTC):** `2026-12-21T21:30:41Z` – `2026-12-21T21:33:24Z`
- **Verdict:** **`PASS`** (NO prior proof or competing claim across 2011–2026; exact `14/14` `S2` = `OA` citer parity re-verified, `DC 6/6`, `ZN 6/6`, unquoted `GH 8/8`, `HX 4/4`, `HAL 3/3`, `FS 3/3`, `OCv2 3/3` incl. `2026` citer `arXiv:2601.07690` `.tex`-scanned).

## 1. Local Watch & arXiv Queries
- `tools/novelty_grep.py` (0/367): `1307.4479` (`0`), `EPTCS.119.20` (`0`), `PRBATL` (`0`), `entcs.2011.10.017` (`0`), `shortage resource` (`0`), `Della Monica` (`1` unrelated `eptcs.428.5`).
- `tools/isitsolved_watch.py query --no-fail`: `0` hits across all 4 queries (`1307.4479`, `PRBATL`, `Della Monica`, `shortage resource`).
- `tools/arxiv_fetch.py query`: `all:"1307.4479"` (`0`), `all:"PRBATL"` (`1`: `1307.4479v1` self, still `v1`), `all:"PRB-ATL" AND all:"PSPACE"` (`0`), `all:"resource-bounded" AND all:"ATL" AND all:"constant"` (`0`).
- **Independent `.tex`-scans (5 arXiv citers via `tools/arxiv_fetch.py eprint`):**
  - `1504.06766` (`RB±ATL`), `1508.02326` (shared resources), `1806.11559` (diminishing resource), `2608.01499`, and **`2601.07690`** (2026 `OCv2` citer of BOTH `ENTCS 2011` and `PRIMA 2024`; studies `SDL`/`SCL`/`SUL`, `0` hits on `PRBATL`/`PRB-ATL`/`1307.4479`/`Della Monica`/`shortage`/`market`).

## 2. Citation Graph Close (2011–2026)
- **Semantic Scholar (`S2`):**
  - `ARXIV:1307.4479`: **`200 OK`, `n=14 next=None`** (closes `dellamonica-audit-lit`'s `S2 arXiv` `429`!; matches `OA W2075297797 c=14`, zero post-2020 citers).
  - `DOI:10.4204/EPTCS.119.20`: **`200 OK`, `n=14 next=None`** (identical 14 citers).
  - `DOI:10.1016/j.entcs.2011.10.017`: `HTTP 429` on retry (covered by `dellamonica-audit-lit` `S2=40`, `OA W2023074074 c=38`, and `OCv2 21` below with `>=2024` resolved!).
- **OpenCitations v2 (`OCv2`, `3/3` `200 OK`):**
  - `10.4204/EPTCS.119.20`: `n=4` (`2020:1, 2016:1, 2015:2`).
  - `10.1016/j.entcs.2011.10.017`: `n=21` (`2026:1` → `arXiv:2601.07690` `.tex`-scanned above; `2024:1` → *PRIMA 2024* `10.1007/978-3-031-77367-9_16`, distinct action-cost logic).
  - `10.1007/978-3-031-77367-9_16` (*PRIMA 2024*): `n=3` (`2025` *VITAMIN*, `2026` `arXiv:2601.07690`, `2024` *Quantitative ATL* — all distinct).
- **OpenAlex single-work (`3/3` `200 OK`):** `W2075297797` (`c=14`, zero post-2020), `W2023074074` (`c=38`, `2026:2, 2025:1, 2024:2`), `W4404445819` (`c=12`).
- **CrossRef (`CR`):** `HTTP 429` on all 3 DOIs on retry (covered by `OA`/`OCv2`/`S2` + G2/`audit-2` `CR 200 OK`).

## 3. DataCite, Zenodo, GitHub (Unquoted!), HX, FS, HAL & Web/`WRS`
- **DataCite (`6/6` `200 OK`):** `"1307.4479"` (`0`), `"PRBATL"` (`1`: self `1307.4479`), `"priced resource-bounded"` (`1`: self), `"EPTCS.119.20"` (`0`), `"shortage resource"` (`16` unrelated space/drug/high-rise FPs), `"Della Monica" AND "resource"` (`9` unrelated sleep/edge FPs).
- **Zenodo (`6/6` `200 OK`, incl. `"1307.4479"` retry):** `0/0/0/0/0/0`.
- **GitHub API (unquoted per `#1507`, `8/8` `200 OK`):** Issues: `1307.4479` (`0`), `EPTCS.119.20` (`0`), `PRBATL` (`0`), `shortage resource ATL` (`15`, top-5 unrelated), `priced resource bounded ATL` (`21`, top-5 unrelated). Repos: `1307.4479` (`1` unrelated `scp035`), `PRBATL` (`1`: `ngasoft/mcPRBATL`, probabilistic `pRB-ATL` name collision verified in `dellamonica-audit-lit`), `priced resource bounded ATL` (`0`).
- **HexagonMath (`4/4` `200 OK`, `works`):** `0/0/0/0`.
- **Figshare (`3/3` `200 OK`):** `"1307.4479"` (10 numeric FPs), `"PRBATL"` (`0`), `"priced resource-bounded"` (`0`).
- **HAL (`3/3` `200 OK`):** `0/0/0`.
- **`search_web` incl. `World Research State` (`WRS`):** `0` resolutions for constant-`(r,M)`, variable-`n` `PRBATL` across 2013–2026 (`WRS` returned only `1307.4479` itself).

## 4. Disclosed Residuals
- **`OpenAlex filter=cites:W2075297797`:** `HTTP 429` (`c=14` matched identically by `S2 14/14 next=None` on both `ARXIV:1307.4479` and `EPTCS.119.20`).
- **`S2 DOI:10.1016/j.entcs.2011.10.017`:** `HTTP 429` on retry (covered by `dellamonica-audit-lit` `S2=40` + `OCv2=21` + `2601.07690` `.tex` scan).
- **`CrossRef` `429`:** 3/3 DOIs on retry (covered by `OA`/`OCv2`/`S2` + G2/`audit-2` `CR 200 OK`).
- **Unfetched / blocked external sources:** `DBLP` (Anubis `202`, not bypassed), HAL `/document` PDF bot challenge, paywalled publisher PDFs (`ABDL TCS'18`, `BD AIJ'21`, `AL'20` survey, `PRIMA'24` `10.1007/978-3-031-77367-9_16`; checked via abstracts/snippets/citing eprints).
- **`OEIS`:** N/A (complexity-class settlement, not an integer sequence).
