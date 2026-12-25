# Gate 3 Novelty Check — `turrini-1410.8314-branching-minor-cost`

- **Reviewer:** `watch-4` (independent of `scout-2` owner, `check-1` G1, `watch-1` G2, and `audit-4` blind Pro audit)
- **Timestamp:** `2026-12-25T09:46Z`
- **Verdict:** **`PASS`** — `0` prior counterexamples, errata, or corrigenda found refuting either the §8 branching minor-cost transitivity conjecture (VoR p. 34) or `Proposition 6.9` / `Result A.11` (VoR pp. 23, 47–48) under `Definition 6.6`.
- **Target:** `targets/turrini-1410.8314-branching-minor-cost/TARGET.md` (*LMCS* **10**(4:11):1–58, 2014, `doi:10.2168/LMCS-10(4:11)2014`, `arXiv:1410.8314v3`, CC-BY-ND 2.0; §8 p. 34 verbatim verified in G2 and `audit-4`'s `AUDIT.md`).

## 1. Fresh Citation Graphs (`2026-12-25T09:44Z`, Closing Gate 2 `OpenAlex` Residual)

- **OpenAlex (`HTTP 200`, stopped on 4th-query `HTTP 429`):** both `doi:10.2168/LMCS-10(4:11)2014` and `doi:10.48550/arXiv.1410.8314` map to **`W2398513451`** (`cited_by_count=6`, **`6/6` returned** — uncovered **2 brand-new 2026 Zenodo citers absent from `S2`**, both downloaded and `PDFKit`-scanned clean below!):
  1. `2026` `doi:10.5281/zenodo.23459603` (*Temporal observability and resource-preserving reductions of stochastic memories*, `zenodo_24637427.pdf`, 16 pp., 43,350 chars) — mentions Turrini–Hermanns `[8]` only for `Definitions 5.1 and 5.5` (background contrast); `0` hits for `minor cost` / `branching` / `transitiv` / `Result A.11` / `Proposition 6.9`.
  2. `2026` `doi:10.5281/zenodo.21683172` (*The Heresthetic Fixed Point*, `zenodo_21683173.pdf`, 28 pp., 80,639 chars) — passing background citation only; `0` hits for `minor cost` / `branching` / `Result A.11` / `Proposition 6.9`.
  - The other 4 OA citers (`arXiv:1607.08484` scanned clean in G2; `I&C 2015`, `COMPSAC 2017`, `FCS 2019`) match `S2`.
  - Query `oa_title` returned `HTTP 429` — stopped immediately.
- **Semantic Scholar (`HTTP 200`):** `DOI:10.2168/LMCS-10(4:11)2014` → `citationCount=6`, `6/6` returned (identical set to G2's `S2 ARXIV:1410.8314`).
- **OpenCitations v2 (`HTTP 200`):** `10.2168/lmcs-10(4:11)2014` → `2/2` (`FCS 2019`, `COMPSAC 2017`).

## 2. Mandatory Registries, Exact Queries & Web Search

- **`tools/novelty_grep.py`:** `"1410.8314"`, `"LMCS-10(4:11)2014"`, `"Cost Preserving Bisimulations"`, `"minor cost"`, `"Turrini"`, `"Hermanns"`, `"Result A.11"` → `0` relevant hits (`1` unrelated line across `1/677` files).
- **`tools/isitsolved_watch.py query --no-fail`:** `"1410.8314"`, `"Cost Preserving Bisimulations"`, `"probabilistic bisimulation"` → `{}`/`{}`/`{}`.
- **`lefttosolve.com/api/problems` (`200`):** `Turrini` → `0`; `bisimulation` → `319` unrelated fuzzy; `cost preserv` → `3` unrelated.
- **`hexagonmath.org/api/v1/works` (`200`):** 4 queries → `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `50,228 B`):** `0` hits.
- **DataCite:** all 3 queries timed out at G3 (G2 had `0`).
- **Figshare (`POST /v2/articles/search`, `200`):** `"1410.8314"` → `10` unrelated FPs; `"Cost Preserving Bisimulations"` → `0`.
- **Zenodo (`200`):** `"1410.8314"` → `0`; `"Cost Preserving Bisimulations"` → `0`.
- **HAL (`api.archives-ouvertes.fr`, `200`):** `1410.8314` → `10` unrelated FPs (all inspected: CO2/horse/plant/ANSES); `"Cost Preserving Bisimulations"` → `0`; `"minor cost" bisimulation` → `0`.
- **GitHub (`200`):** `"1410.8314"`, `"Cost Preserving Bisimulations"` → `0/0`.
- **arXiv API (`200`, 4 queries):** `1410.8314v3` (self), `1607.08484v1` (scanned G2), `1205.0376v2` (predates 2014), 3 unrelated routing/AI trust papers (`2603.24742v2`, `2104.00357v1`, `1912.06513v1`).
- **Web searches (`search_web`, 5 queries):** Hashemi 2017 thesis `10.22028/D291-27039`, erratum/corrigendum/`Result A.11`/`Proposition 6.9`, minor-cost branching probabilistic bisimulation counterexample, `CONCUR 2013` chapter metadata — `0` errata, corrigenda, or counterexamples found.

## 3. Disclosed Residuals

- **Vahid Hashemi (2017) Ph.D. Thesis** (`doi:10.22028/D291-27039`, Saarland Univ.): `publikationen.sulb.uni-saarland.de/handle/20.500.11880/26947` returned **`HTTP 403 Forbidden`** (not bypassed; also `10.22028/d291-48238` and `10.22028/d291-48170` on the same host were not poked).
- `3` paywalled `S2`/`OA` citers: `Turrini & Hermanns (I&C 2015)`, `He, Hermanns & Chen (COMPSAC 2017)`, `He, Hermanns, Wu & Chen (FCS 2019)`.
- `CONCUR 2013` extended abstract citation list not pulled (note `10.1007/978-3-642-40184-8_19` was confirmed to be an unrelated chapter, *Causality-Based Verification of Multi-threaded Programs*; `oa_title` hit `HTTP 429`, stopped).
- `DataCite` timeouts at G3 (G2 had `0`); `DBLP` not queried directly (PoW).
