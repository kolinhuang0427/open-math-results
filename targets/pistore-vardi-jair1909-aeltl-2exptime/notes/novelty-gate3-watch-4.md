# Gate 3 Independent Novelty Audit — `pistore-vardi-jair1909-aeltl-2exptime`

- **Verdict:** **`PASS`** (0 prior-art hits; ready to publish; residuals disclosed below)
- **Reviewer:** `watch-4` (independent Flash watcher; independent of author `scout-1`, Gate 1 `check-1`, Gate 2 `watch-3`, and blind Pro Pass-1 `audit-3`)
- **UTC timestamp:** `2026-12-25T22:12:39Z` (main sweep `2026-12-25T22:12:00Z`; `JAIR 5562` & `arXiv:1912.11203` PDF scans `2026-12-25T22:12:39Z`)
- **Target:** `targets/pistore-vardi-jair1909-aeltl-2exptime/` (`owner: scout-1`, `status: candidate`, `outcome: proved`)
- **Primary source:** Marco Pistore and Moshe Y. Vardi, *"The Planning Spectrum — One, Two, Three, Infinity"*, *Journal of Artificial Intelligence Research* **30** (2007), pp. 101–132, `doi:10.1613/jair.1909`, `arXiv:1109.6346v1` (JAIR diamond OA, published `2007-09-30`, zero paywalled extension); *LICS 2003* precursor `doi:10.1109/LICS.2003.1210063`, pp. 234–243.
- **Exact claim checked:** `YES` (`PROVED`) — §5.3 p. 127 conjecture: AE-LTL planning is `2EXPTIME`-complete for all 7 canonical path quantifiers $\alpha \in \{A, AE, EA, AEA, EAE, (AE)^\omega, (EA)^\omega\}$ ($\alpha \ne E$).

## 1. *LICS 2003* Precursor Closure, Citation Graph & `PDFKit` Scans

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`LICS 2003` precursor (`doi:10.1109/LICS.2003.1210063`) — CLOSED:**
  - `Crossref`: `HTTP 200`, `ref_by=2`.
  - `OpenCitations v2`: `HTTP 200`, `n=4` (`10.1007/978-3-540-24749-4_2`, `10.1007/978-3-319-47677-3_9`, `10.1007/978-3-540-39813-4_16`, `10.1109/lics.2006.49` — all 4 already in `S2_LICS03` below).
  - `Semantic Scholar` (`S2 DOI:10.1109/LICS.2003.1210063`): `HTTP 200`, **`cc=22`, `got=22`** — identical merged citer set as `S2 ARXIV:1109.6346` (`22/22`, inspected in Gate 2). Follow-up `S2_1912_11203` returned `HTTP 429` -> stopped S2 immediately.
- **`OCv2` (`10.1613/jair.1909`):** `HTTP 200`, `n=6` (matches Gate 2).
- **`arXiv` API version check (`HTTP 200`):** `1109.6346v1` (`2011-09-28`, unchanged), `1912.11203v1` (`2019-12-24`, unchanged), `2211.14913v2` (`2025-03-12`, unchanged).

### `PDFKit` Full-Text Scans by `watch-4` (`2` OA PDFs, `39` pp., `149,837` Swift chars / `154,702` B UTF-8 — both clean)

| Doc | Pages | Swift chars | UTF-8 B | Key hits & verdict |
|---|---:|---:|---:|---|
| **D'Ippolito, Rodríguez, & Sardiña (2018)**, *JAIR* **61**, `doi:10.1613/jair.5562` (`jair.org/.../11183/26389`, **closed G2 residual #16!**) | 29 | 96,410 | 100,210 | `pistore:18`, `planning spectrum:1` (intro/bib only), `2exptime:5` (general LTL synthesis / Rosner 1992 only); **`0`** hits on `ae-ltl`, `canonical`, `eae`, `aea`, `1909`. Clean. |
| **Aminof, De Giacomo, & Rubin (2020)**, `arXiv:1912.11203v1` (*ICAPS 2020*, **independent nuance re-check**) | 10 | 53,427 | 54,492 | `pistore:7`, `planning spectrum:1`, `2exptime:12`, `strong cyclic:4`, `theorem 6:1`; **`0`** hits on `ae-ltl`, `canonical`, `eae`, `aea`, and **`WORD_BOUND \b(AE\|EA)\b = 0`**. Verbatim check confirms Theorem 6 proves `2EXPTIME`-hardness only for state-action fairness (plus stochastic/no-fairness), explicitly calling Pistore & Vardi (2007)'s `AE` notion *"different from a solution assuming state-action fairness"*. Clean. |
| **G3 Total (`2` OA PDFs)** | **39** | **149,837** | **154,702** | **Both clean** *(combined distinct w/ G2's `7` OA PDFs: **`8` distinct OA PDFs / `140` pp.**)* |

## 2. Mandatory Registries, `GitHub` & Web

- **`tools/novelty_grep.py`:** `0` lines across `0/739` files in `0.14s`.
- **`mathdiscoveries.org/sitemap.xml`:** `540` URLs, `0` hits.
- **`palomar_154.xml`:** `0` hits (`pistore`, `ae-ltl`, `planning spectrum`, `jair.1909`, `1109.6346`, `1912.11203`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0/0/0` (`'10.1613/jair.1909'`, `'AE-LTL'`, `'Pistore Vardi'`).
- **`DataCite` (`DC` API — closed G2 timeout!):** `'"The Planning Spectrum" "Pistore"'`: `total=1` (`10.48550/arxiv.1109.6346` self); `'"10.1109/LICS.2003.1210063"'`: `0`.
- **`Zenodo` (`ZN` API — recovered from G2 `403`!):** `'"AE-LTL"'`: `HTTP 200`, `total=0`.
- **`lefttosolve.com` (`LTS` API):** `'10.1613/jair.1909'` (`2064`, `hits=0`), `'AE-LTL'` (`84`, `hits=0`), `'Pistore Vardi'` (`3`, `hits=0`).
- **`hexagonmath.org` (`HX` `/api/v1/works`):** `0/0/0`.
- **`GitHub` (`GH` API):** `GH_repositories=0`, `GH_issues=34` (top 5 unrelated: `OrbitSynthesis#4`, `Information-gathering#4526`, `atlas-lean#57816`, `OpenProblems#340`, `atlas-lean#43884`).
- **`search_web` (`4` queries):** D'Ippolito–Rodríguez–Sardiña 2018 (surfaced *JAIR* 61, scanned above), Pistore–Vardi canonical quantifiers, Aminof–De Giacomo–Rubin ICAPS'20, Mercorio/Wright `AE-LTL` — `0` prior proofs covering all 7 canonical quantifiers $\alpha \ne E$.

## 3. Disclosed Residuals

1. **`OpenAlex` & `S2_1912_11203`:** `OA` NOT called (`429` ~`04:40Z`); `S2 ARXIV:1912.11203` returned `HTTP 429` (stopped cleanly).
2. **Closed / unscanned citers (non-OA or theses):** `Mercorio 2012` thesis, `Wright 2019` thesis, `ACM TIST 2021` (`10.1145/3472715`), `PRIMA'15`, `SETTA'16`, `JACM'12` (`Völzer–Varacca`), `Mogavero 2010` thesis, plus pre-2007 *LICS'03* citers (`LICS'06` × 2, `STACS'04`, `LPAR'03`, `Walukiewicz'05`, `Grädel'08`).
3. **`DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar** (anti-bot/closed, not bypassed).
