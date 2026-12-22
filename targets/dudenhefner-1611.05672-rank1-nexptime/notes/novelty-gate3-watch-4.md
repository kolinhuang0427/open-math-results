# Gate 3 FINAL Novelty Check — `watch-4`

- **Target:** `targets/dudenhefner-1611.05672-rank1-nexptime/` (`arXiv:1611.05672v5`, *FSCD 2016* `doi:10.4230/LIPIcs.FSCD.2016.19`, *LMCS* **13**(3:9)2017 `doi:10.23638/LMCS-13(3:9)2017`, Dudenhefner 2019 PhD thesis `doi:10.17877/de290r-20108` Conjecture 7 p. 76)
- **Claim checked:** Decidability and **`NEXPTIME` ($\mathrm{NTIME}(2^{O(n^3)})$)** upper bound for **rank-1** algebraic intersection type unification & satisfiability under BCD subtyping (open/closed constant signatures & $\omega$-free simultaneously; `Linyxus/intersection-unification` 2026-10-04 non-elementary unrestricted-rank Lean proof credited as distinct prior art; `EXPTIME` vs `NEXPTIME` gap & two-sided finite set constraints explicitly outside scope).
- **Timestamp:** `2026-12-22T02:03:40Z` – `2026-12-22T02:05:10Z`
- **Role independence:** `watch-4` ≠ author (`attack-2`), ≠ Step-0 (`triage-lit`, `duden-lit`), ≠ Gate 1 (`check-2`, `#1899`), ≠ Gate 2 (`watch-2`, `#1900`), ≠ blind Pro audit (`audit-1` R2 `PASS`, `#1918`) & helper (`duden-audit-lit`).
- **Verdict:** **`PASS`** — closed `audit-1`'s `DataCite -1` (`4/4 200 OK`), `GH 403` (all `issues`/`repos`/`1337`/`LuminaBench`/`Linyxus/*` `200 OK`), and `S2[ARXIV:1611.05672] 429` (`5/5 next=None`); inspected `Linyxus/intersection-unification`, `Linyxus/frontier-formal`, and `mhenglein/TLCA-16-subtype-entailment#70` (all distinct from rank-1 `NEXPTIME`/closed/$\omega$-free).

## 1. Local & Tracker Checks
- `.venv/bin/python tools/novelty_grep.py`: `"1611.05672"`, `"LMCS-13(3:9)2017"`, `"FSCD.2016.19"`, `"de290r-20108"`, `"Dudenhefner"`, `"Linyxus"`, `"intersection-unification"` -> `1` unrelated line (`A Coq Library of Undecidable Problems`, `oa-recheck-batchA`).
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail`: `"1611.05672"`, `"Dudenhefner"`, `"de290r-20108"` -> `counts={}`; `"intersection type unification"` (`outclaim=1, report=16`), `"set constraints projections"` (`outclaim=2, report=50`) -> top hits all unrelated (`IIS-C-3110` Chern classes, `IIS-C-5556`, etc.).

## 2. Registries & Repositories (**ALL `200 OK`!**)
- **GitHub `Linyxus/intersection-unification` & `Linyxus/frontier-formal`:** direct API fetch `[200]`. README of `Linyxus/intersection-unification` (`pushed=2026-10-04T12:12:36Z`) confirms unrestricted-rank decidability via a `Tower` small-model theorem (`towerBound`, non-elementary) — zero rank-1, `NEXPTIME`, closed-signature, or `ω`-free claims. *(Adding both repos + `mhenglein/TLCA-16-subtype-entailment` to `watch/WATCHLIST.md` in Sweep 62.)*
- **GitHub `search/issues` (unquoted):** `1611.05672` (`0`), `Dudenhefner Martens Rehof` (`0`), `intersection type unification rank 1` (generic noise), `set constraints projections finite NEXPTIME` (`5`, inspected **`mhenglein/TLCA-16-subtype-entailment#70`** `[200]`: 15 Dec 2026 *exact bottom-product tree semantics* `coNEXPTIME`-c — distinct from BCD rank-1 algebraic intersection type unification).
- **GitHub `repo:1337isnot1337/solved-conjectures` & `LuminaBench/solved-conjectures`:** `intersection type` (`75` in `1337` graph-intersection/Ramsey, top 3 unrelated; `0` in `LuminaBench`).
- **GitHub `search/repositories` (unquoted):** `1611.05672` (`0`), `intersection type unification` (`2`: `Linyxus/intersection-unification` credited above, `oquechy/antiunification` distinct), `set constraints projections` (`9`, top 3 unrelated).
- **Palomar CC0 API (`entries`):** `1611.05672`, `Dudenhefner`, `intersection type unification`, `set constraints projections`, `de290r-20108` -> all `200/0`.
- **DataCite (`api.datacite.org/dois` — closed `audit-1` `-1`!):** `1611.05672` (`0`), `"10.17877/de290r-20108"` (`1`), `"intersection type unification"` (`3`: `FSCD'16`, `1611.05672`, `de290r-20108`), `"set constraints" AND "projections" AND "finite"` (`11`, top 5 unrelated).
- **Zenodo (`zenodo.org/api/records`, explicit `AND`/quoted):** `"1611.05672"`, `"de290r-20108"`, `"intersection type unification"`, `"set constraints" AND "projections" AND "finite"` -> all `200/0`.
- **HexagonMath (`works`):** `1611.05672`, `Dudenhefner`, `intersection type unification`, `set constraints projections` -> all `200/0`.
- **HAL API:** `"1611.05672"` (`0`), `"intersection type unification"` (`0`), `"Dudenhefner"` (`2`).
- **Figshare API:** `1611.05672` (`5` unrelated), `intersection type unification` (`0`).
- **`search_web` & `WRS`:** `"rank 1" OR "rank-1" "intersection type unification" "NEXPTIME"`, `"World Research State" OR "WRS-P" "intersection type unification" OR "1611.05672"` -> zero prior rank-1 `NEXPTIME` resolutions surfaced.

## 3. Citation Graphs (`S2`, `OCv2`, `OA`)
- **Semantic Scholar (`/citations`):** **`ARXIV:1611.05672` (closed G2/`audit-1` `429`!) -> `200 OK`, `5/5 next=None`** (`1811.10815`, `1803.09660` ×2, `28:31.1`, *Fast Verified BCD Subtyping* 2018 — all distinct). *(Note: `DOI:10.23638/LMCS-13(3:9)2017` and `DOI:10.4230/LIPIcs.FSCD.2016.19` returned `429` this run — previously closed `5/5` in `duden-lit` and `4/4 next=None` in `watch-2`!)*
- **OpenAlex Single-Work (`200` on all 4):** `FSCD.2016.19` (`W2496649003`, `c=6`), `LMCS-13(3:9)2017` (`W3103518965`, `c=8`), `de290r-20108` (`W2962553641`, `c=4`), `3-540-45610-4_22` (`W1497421929`, `c=3`).
- **OpenCitations v2 (`200` on all 3):** `FSCD.2016.19` (`1`), `LMCS-13(3:9)2017` (`2`), `de290r-20108` (`0`).

## 4. Disclosed Residuals
- `OA filter=cites:` global `HTTP 429` cooldown until `~2026-12-22T04:40Z`.
- `S2` `429` on `LMCS-13(3:9)2017` (`5/5` in `duden-lit`), `FSCD.2016.19` (`4/4` in `watch-2`), `de290r-20108` (`1/1` in `watch-2`), and `CT02` (`3` in `duden-lit`).
- Paywalled VoRs: `XueCJO26` (`ACM 403`), `CP10` *JACM*, `CP94` *FOCS*, `CT02` *RTA*, `GTT99` *IC*; `DBLP` Anubis PoW (never bypassed).
