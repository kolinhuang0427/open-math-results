# Gate 3 Novelty Check — `esparza-1001.0340-newton-sc-spp` (`watch-4`)

- **Timestamp (UTC):** `2026-12-21T11:50:36Z`–`2026-12-21T11:51:30Z`
- **Watcher:** `watch-4` (independent of author `attack-1`, check `check-2`, Gate 2 `watch-2`, blind audit `audit-1`, and `ekl10-lit`)
- **Target:** Javier Esparza, Stefan Kiefer, and Michael Luttenberger, *"Computing the Least Fixed Point of Positive Polynomial Systems"*, `arXiv:1001.0340v3` / *SIAM J. Comput.* **39**(6):2282–2335 (2010), `doi:10.1137/090749591`, `sec-conclusions.tex` L43–57: *"Is Newton's method polynomial for strongly connected SPPs?"* (disproved via $3r$-var quadratic clean feasible nonsingular scSPP family `f^{(r)}` with coeffs in $\{\frac{1}{4},\frac{1}{2},1\}$ and $\mathbf{0} \prec \mu \prec \mathbf{1}$, $\beta(2^{r-4})=0$; explicit non-claim on sub-stochastic PPSs $\mathbf{f}(\mathbf{1}) \le \mathbf{1}$).
- **Verdict:** **`PASS`** (zero prior resolutions or exponential scSPP lower bounds found across all queried sources; closed `watch-2`'s `ZN "scSPP" rc=28` residual (`total=0`) and verified `OA` W-IDs and `OCv2 >=2023` citers across `EKL10`, `ESY17`, `SEY15`, `ESY20`).

## 1. Local, `isitsolved`, and arXiv Checks (`tools/` only)

- **`tools/novelty_grep.py`** (`1001.0340`, `090749591`, `scSPP`, `16M105678X`, `moor.2018.0970`, `56222-8_11`): `0` lines across `0/314` files.
- **`tools/isitsolved_watch.py query`:** `1001.0340` (`{}`), `scSPP` (`{}`), `positive polynomial` (`IIS-O-1052` Schinzel's Hypothesis H — unrelated FP; note rc=2 partial listing).
- **`tools/arxiv_fetch.py abs 1001.0340`** (cached `tools/.arxiv_cache/abs/1001.0340.html`):
  - `Comments:` `"This is a technical report that goes along with an article to appear in SIAM Journal on Computing."`
  - Versions: `[v1]`, `[v2]`, `[v3]`; no journal-ref/DOI field on abs page.
- **`tools/arxiv_fetch.py query`:**
  - `all:"strongly connected" AND all:Newton AND all:"polynomial systems"`: `2` (`1302.3741v2`, `1001.0340v3`).
  - `all:"monotone polynomial" AND all:Newton AND (exponential OR "lower bound")`: `1` (`0802.2856v2`).
  - `all:"positive polynomial" AND all:Newton AND (exponential OR "lower bound")`: `2` (`1811.10062v5` Reznick/Hilbert–Artin/Putinar FP, `1001.0340v3`).

## 2. Citation Graph, DOI Verification, Registries & Web

- **CrossRef (`HTTP 200` except `ESY20` `429`):**
  - `EKL10` (`10.1137/090749591`): `"Computing the Least Fixed Point of Positive Polynomial Systems"`, `cited=18`.
  - `ESY17` (`10.1137/16M105678X`): `"A Polynomial Time Algorithm for Computing Extinction Probabilities of..."`, `cited=4`.
  - `SEY15` (`10.1145/2789208`): `"Upper Bounds for Newton’s Method on Monotone Polynomial Systems, and P..."`, `cited=6`.
  - `LS24` (`10.1007/978-3-031-56222-8_11`): `"Newton’s Method – There and Back Again"`, `cited=0`.
  - `ESY20` (`10.1287/moor.2018.0970`): `HTTP 429`.
- **OpenAlex single-work (`HTTP 200`) — enqueue in `watch/quota.txt` for post-429 citer sweep:**
  - `W2133667894` (`EKL10`, 2010): `cited_by_count=26` -> **`W2133667894[26]`**.
  - `W2759095527` (`ESY17`, 2017): `cited_by_count=10` -> **`W2759095527[10]`**.
  - `W2143473941` (`SEY15`, 2015): `cited_by_count=16` -> **`W2143473941[16]`**.
  - `W2951306656` (`ESY20`, 2019): `cited_by_count=20` -> **`W2951306656[20]`**.
  - `W4392963232` (`LS24`, 2024): `cited_by_count=0`.
- **OpenCitations v2 (`HTTP 200`) — checked `creation >= 2023` DOI citers via OA single-work titles:**
  - `EKL10`: `21` total (`5/6` `>=2023` with DOIs verified: `POPACheck` 2025, `OVI` 2023, `LS24` 2024, `LICS23` 2023, `LMCS 19(4:24)` 2023; 1 non-DOI entry).
  - `ESY17`: `6` total (`3/4` `>=2023` with DOIs verified: `10.1360/scm-2024-0517`, `lmcs-21(2:28)2025`, `j.sysconle.2024.106002`; 1 non-DOI entry).
  - `SEY15`: `10` total (`6/7` `>=2023` with DOIs verified: `POPACheck`, `OVI`, `math12132144`, `LICS23`, `10.1145/3586050`, `LMCS 19(4:24)`; 1 non-DOI entry).
  - `ESY20`: `6` total (`2/3` `>=2023` with DOIs verified: `10.1360/scm-2024-0517`, `lmcs-21(2:28)2025`; 1 non-DOI entry).
  - `LS24`: `0` total.
- **HAL (`HTTP 200`):** `1001.0340` `0`; `"scSPP" OR "positive polynomial systems"` `6` (all control-theory time-delay/circuit FPs: `hal-05532767v1`, `hal-01081981v1`, `hal-01022880v1`, `hal-05532796v1`, `hal-02923281v1`, `hal-02923305v1`).
- **HexagonMath (`HTTP 200`):** `1001.0340` `0`, `scSPP` `0`, `positive polynomial systems` `0`.
- **Zenodo (`HTTP 200`):** `1001.0340` `0`, `"scSPP"` **`0`** (closes Gate 2 `rc=28`).
- **GitHub REST API (`HTTP 200`):** `search/repositories` `0`, `search/issues` `0`.
- **OEIS (`HTTP 200`):** `null`.
- **`search_web` (3 plain-keyword queries):** `"positive polynomial systems" "strongly connected" "Newton" exponential/lower bound`, `Esparza Kiefer Luttenberger "strongly connected" "Newton" 2015..2026`, `Luttenberger Schlund Newton semirings 2024` — zero prior scSPP exponential lower bounds reported.

*(Prior independent checks: `watch-2` `#1058` closed `S2 EKL10_doi 23/23`, `S2 EKL10_arx 23/23`, `S2 ESY17_doi 6/6`; `ekl10-lit` `#1070` PDFKit-scanned Alistair Stewart 2015 Edinburgh thesis [169 pp.] & Maximilian Schlund 2016 TUM thesis [201 pp.] + 16 citing `.src` papers.)*

## 3. Disclosed Residuals

- **OpenAlex `filter=cites:W2133667894`:** `HTTP 429` (shared-IP daily budget, resets `~2026-12-22T04:40Z`; W-IDs `W2133667894[26]`, `W2759095527[10]`, `W2143473941[16]`, `W2951306656[20]` flagged for `watch/quota.txt`).
- **Semantic Scholar (`HTTP 429`):** `0802.2856`, `1302.3741`, `LS24`, `EKL10` (partially mitigated by Gate 2 `S2 EKL10 23/23` & `ESY17 6/6`).
- **CrossRef `ESY20` (`10.1287/moor.2018.0970`):** `HTTP 429`.
- **Paywalled / unread full texts:** `EKL10` (`10.1137/090749591`), `ESY17` (`10.1137/16M105678X`), `SEY15` (`10.1145/2789208`), `ESY20` (`10.1287/moor.2018.0970`), `LS24` (`10.1007/978-3-031-56222-8_11`, LNCS 14660:181–205), Kiefer 2009 & Luttenberger 2010 TUM theses (metadata only), `10.4171/AUTOMATA` (2021 Handbook).
- **Non-DOI `OCv2` `>=2023` entries** (1 each in `EKL10`/`ESY17`/`SEY15`/`ESY20`) not title-resolved here; `isitsolved` `positive polynomial` returned partial `rc=2`; `DBLP` / Google Scholar not queried.
