# Gate 3 Independent Final Novelty Receipt — `watch-4`

- **Target:** `targets/bozzelli-1106.1239-pmc-ef-decidable/`
- **Primary sources:** Laura Bozzelli, *New results on pushdown module checking with imperfect information*, `arXiv:1106.1239v1` (`2011-06-07`, `GandalfPaper31.tex` L297–303 & L649–650); *GandALF 2011*, *EPTCS* **54**:162–177 (`doi:10.4204/EPTCS.54.12`, `OA:W2015563316`); companion `ALMSV 2013` (*Inf. Comput.* **223**:1–17, `doi:10.1016/j.ic.2012.11.005`, `OA:W2281681012`).
- **Claim checked:** Pushdown module checking with imperfect information for stable environment-only OPDs with visible stack content depth against `CTL(EF, AG)` is **undecidable (`coRE`-hard even in program complexity)** — disproving Bozzelli's 15.5-yr conjecture.
- **Independence:** `watch-4` is strictly independent of author (`attack-1`), Step-0 (`watch-3` / `bozzelli-lit`), Gate 1 (`check-1`), Gate 2 (`watch-1`), blind Pro auditor (`audit-1`), and `bozzelli-audit-lit`.
- **Window (UTC):** `2026-12-21T22:27:24Z` – `2026-12-21T22:29:47Z`
- **Verdict:** **`PASS`** (NO prior disproof or resolution found across 2011–2026; closes `watch-1` G2 `GH` `Errno 61` on `stack height module checking`).

## 1. Local Watch & arXiv Queries
- `tools/novelty_grep.py` (0/376 relevant): `1106.1239` (`0`), `EPTCS.54.12` (`0`), `pushdown module checking` (`0`), `j.ic.2012.11.005` (`0`), `stable OPD` (`0`), `Bozzelli` (`2` unrelated lines).
- `tools/isitsolved_watch.py query --no-fail`: `0` hits across all 3 queries (`1106.1239`, `Bozzelli`, `pushdown module checking`).
- `tools/arxiv_fetch.py query`: `all:"1106.1239"` (`0`), `all:"pushdown module checking" AND all:"imperfect information"` (`1`: `1106.1239v1` self, still `v1`), `all:"Bozzelli" AND all:"module checking" AND all:"EF"` (`0`).
- **Independent `.tex`-scans (3 arXiv citers via `tools/arxiv_fetch.py eprint`):** `2003.04728` (*LMCS* 2026), `1709.02107`, and `2305.02967` — `0` hits on `CTL(EF, AG)` / `EF-fragment` / `visible stack content depth` (only `.bbl` citations to `10.4204/EPTCS.54.12`).

## 2. Citation Graph Close (2011–2026)
- **Semantic Scholar (`S2`):**
  - `DOI:10.4204/EPTCS.54.12`: **`200 OK`, `n=8 next=None`** (`2024`: *Playing Quantitative Games Against an Authority*, `2020`: `2003.04728`, `2019`: *Streaming Rewriting Games*, plus 5 earlier citers).
  - `DOI:10.1016/j.ic.2012.11.005` (`ALMSV 2013`): **`200 OK`, `n=40 next=None`** (all post-2017 inspected; distinct).
  - `ARXIV:1106.1239`: `HTTP 429` on retry (covered by `EPTCS.54.12` `8/8` above + `bozzelli-audit-lit` `ARXIV:1106.1239 8/8`).
- **OpenCitations v2 (`OCv2`, `2/2` `200 OK`):** `EPTCS.54.12` (`n=4`), `j.ic.2012.11.005` (`n=16`).
- **OpenAlex single-work (`2/2` `200 OK`):** `W2015563316` (`c=10`, `2024:2, 2020:1, 2019:1, 2017:1, 2015:3`), `W2281681012` (`c=36`, `2026:1, 2024:2, 2023:2`).
- **CrossRef (`CR`):** `HTTP 429` on both DOIs on retry (covered by `bozzelli-audit-lit` `CR`/CSL-JSON exact checks + `OA`/`OCv2`/`S2`).

## 3. DataCite, Zenodo, GitHub (Unquoted!), HX, FS, HAL & Web/`WRS`
- **DataCite (`6/6` `200 OK`):** `"1106.1239"` (`0`), `"EPTCS.54.12"` (`0`), `"Bozzelli" AND "module checking" AND "EF"` (`0`), `"pushdown module checking" AND "imperfect information"` (`1`: self), `"pushdown module checking" AND ("EF" OR "AG" OR "undecidable")` (`1`: self), `"visible stack" AND "module checking"` (`1`: self).
- **Zenodo (`6/6` `200 OK`):** `0/0/0/0/0/0` (incl. `"10.4204/EPTCS.54.12"` & `"1106.1239"`).
- **GitHub API (unquoted per `#1507`, `8/8` `200 OK`, closes G2 `Errno 61`!):** Issues: `1106.1239` (`1`: `atlas-lean#51871`), `EPTCS.54.12` (`1`: `atlas-lean#39182`), `Bozzelli EF` (`2`: `#51871`, `#11231`), `stack height module checking` (`338240`, top-5 unrelated), `pushdown module checking imperfect` (`18`, top-5 `atlas-lean` `#51871/#39182/#11241/#11227` + unrelated). Repos: `1106.1239` (`0`), `pushdown module checking` (`0`), `Bozzelli module checking` (`0`).
- **HexagonMath (`4/4` `200 OK`, `works`):** `0/0/0/0`.
- **Figshare (`3/3` `200 OK`):** all unrelated numeric/keyword FPs / `0`.
- **HAL (`3/3` `200 OK`):** `"1106.1239"` (`0`), `"Bozzelli" AND "module checking"` (`0`), `"pushdown module checking" AND "imperfect"` (`3`: `hal-00345948`, `hal-00479839`, `hal-01260664` — `AMV`/`ALMSV`, already scanned in `bozzelli-lit` & `bozzelli-audit-lit`).
- **`search_web` incl. `World Research State` (`WRS`):** `0` resolutions across 2011–2026 (`WRS` returned only `1106.1239` itself).

## 4. Disclosed Residuals
- **`OpenAlex filter=cites:W2015563316`:** `HTTP 429` (`c=10` vs `S2∪OCv2=9`; `2` pre-2016 recs beyond S2's `8` unenumerated).
- **`S2 ARXIV:1106.1239` & `CR`:** `HTTP 429` on retry (covered by `EPTCS.54.12` `8/8` + `bozzelli-audit-lit` `ARXIV:1106.1239 8/8` & CSL-JSON).
- **Unfetched / blocked external sources:** `JMMP 2024` `ifaamas.org` PDF timeout, `PRIMA 2015` paywall, `AAMAS 2014/2015` `S2 429` in `bozzelli-audit-lit`, `DBLP` Anubis `202` (not bypassed).
- **`OEIS`:** N/A (decidability/undecidability disproof, not an integer sequence).
