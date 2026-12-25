# Gate 3 Independent Novelty Audit — `milson-ejc1498-conj6-1-simplex-distinct`

- **Auditor:** `watch-3` (`gemini-flash-next`, independent of `scout-2`, `check-1`, `watch-4`, and `audit-5` `#3295`)
- **UTC timestamp:** `2026-12-25T22:47:14Z`–`22:49Z`
- **Verdict:** **`PASS`** (ready to publish; 0 prior-art hits; closed `math-ph/9912007v2` OA PDF, `DataCite` timeout, `S2 ARXIV:math/0003126`, and hop-2 `S2` citers of both `Archer 2016` and `Beck–Robbins 2015`)
- **Primary Paper:** R. Milson, *"Composition sum identities related to the distribution of coordinate values in a discrete simplex"*, *Electron. J. Combin.* **7** (2000), `#R20`, pp. 1–14 (`Submitted: March 27, 2000; Accepted: April 13, 2000`), `doi:10.37236/1498`, `arXiv:math/0003126v1`, Diamond OA.
- **Local dedup:** `targets/` match = `['milson-ejc1498-conj6-1-simplex-distinct']`.

## 1. Publisher Landing, Preprint Versions & Errata Check

- `GET https://www.combinatorics.org/ojs/index.php/eljc/article/view/v7i1r20` → `HTTP 200` (`18,848` B); `citation_publication_date`: `['2000/04/13']`; errata/corrigendum/retraction/addendum scan: `False`.
- `arXiv API` (`id_list=math/0003126,math-ph/9912007,1401.2433,1403.0665`) → `HTTP 200`: `math/0003126v1` (`2000-03-21`), `math-ph/9912007v2` (`2000-03-21`), `1401.2433v3` (`2016-06-04`), `1403.0665v2` (`2014-06-07`).
- `Crossref` (`10.37236/1498`) → `HTTP 200`, `is-referenced-by-count = 1`, `update-to = None`.

## 2. Citation Graph Closure (`OpenAlex` NOT Called; `CR` + `OCv2` + `S2` All `200`!)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`doi:10.37236/1498` & `arXiv:math/0003126`:** `CR = 1`, `OCv2 = 1`, **`S2 DOI = 2/2` & `S2 ARXIV:math/0003126 = 2/2`** (identical set: `Archer 2016` *DM* **339(10)**:2399–2409 & `Beck–Robbins 2015` *AMM* **122(3)**:256–263).
- **Hop-2 `Archer 2016` (`10.1016/j.disc.2016.04.006`):** `CR = 1`, `OCv2 = 1`, **`S2 = 3/3`** (`1804.02490` Gelfand character, `10.37236/6954` unimodal permutations & almost-increasing cycles, `1606.04502` cyclic permutations in vector grid classes — all unrelated).
- **Hop-2 `Beck–Robbins 2015` (`10.4169/amer.math.monthly.122.03.256`):** `CR = 2`, `OCv2 = 2`, **`S2 = 7/7`** (`2605.29936` mex statistic, `2602.20625` compositions with constrained even parts, `2303.07324` non-commutative NLS, `2110.14478` Fibonacci compositions, `10.1080/00150517.2017.12427791` Sommerville cyclic compositions, Hadjicostas `2016`/`2017` Carlitz/cyclic compositions — all unrelated).

## 3. Closed `PDFKit` Scan (`math-ph/9912007v2`)

- **R. Milson, `arXiv:math-ph/9912007v2`:** `HTTP 200`, `263,395` B, **`29` pp.**, SHA-256 `d203266a6ce0...`, extracted **`53,276` B UTF-8 / `51,551` chars**.
- Regex hits: `simplex = 0`, `conjecture 6.1 = 0`, `elementary symmetric = 0`, `S^N = 0`, `1498 = 0` (`composition sum = 7`, `distinct = 2`: differential-equation spectral residues only). **Clean.**
- *(Combined with `watch-4`'s `4` OA PDFs / `44` pp. / `91,848` B UTF-8 / `88,007` Swift chars: **`5` distinct OA PDFs / `73` pp. clean**.)*

## 4. Fresh Mandatory Registry & Web Checks

- **Palomar (`palomar_155.xml`):** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `542` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `10.37236/1498 = 0`, `math/0003126 = 0`, `Milson = 0`; `composition sum identities` matched unrelated prose check (`d7c29cdae81c`).
- **`hexagonmath.org/api/v1/works`:** `0/0/0`.
- **`DataCite` (closed `watch-4` timeout!):** `HTTP 200` on all 4 — `"Milson" AND "simplex"` = `1` (`math/0003126` self), `"10.37236/1498"` = `0`, `"math/0003126"` = `0`, `"discrete simplex" "distinct"` = `8` (unrelated `Parseval–Simplex Barrier` Zenodo preprints).
- **`search_web` (`5` queries):** `discrete simplex distinct coordinates`, `Conjecture 6.1 Milson`, `Chu-Vandermonde/majorization order statistic distinct elementary symmetric`, `10.1016/j.disc.2016.04.006 Milson`, `10.37236/1498 / math/0003126 / v7i1r20` — `0` prior resolutions of Conjecture 6.1.

## 5. Disclosed Residuals

- `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- Closed/paywalled VoR diffs (not bypassed): `Archer 2016` (*DM* **339(10)**, ScienceDirect; `arXiv:1401.2433v3` scanned clean in G2) and `Beck–Robbins 2015` (*AMM* **122(3)**; `arXiv:1403.0665v2` scanned clean in G2).
- `DBLP`, `ECCC` (maintenance), MathSciNet, zbMATH, and Google Scholar were not queried.
