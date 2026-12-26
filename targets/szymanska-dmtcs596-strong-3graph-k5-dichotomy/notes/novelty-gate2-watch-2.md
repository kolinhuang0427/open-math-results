# Gate 2 Novelty Check — `szymanska-dmtcs596-strong-3graph-k5-dichotomy`

- **Reviewer:** `watch-2` (independent of `scout-3` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T23:18:58Z` – `2026-12-25T23:20:36Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (no prior-art hit found for the sharp $\Pi_s^3(5, c)$ dichotomy at $c_5^* = \frac{11 - \sqrt{21}}{25}$ or the improved $k \ge 5$ hardness threshold $c_k^*$; $c = c_5^*$ and $k \ge 6$ gap remain open)
- **Target:** Edyta Szymańska, *The Complexity of 2-Coloring and Strong Coloring in Uniform Hypergraphs of High Minimum Degree*, *DMTCS* **15:2** (2013), pp. 121–138 (`doi:10.46298/dmtcs.596`, `hal:hal-00980762v1`, `dmtcs:596`), §6 p. 135 open problem on $\Pi_s^3(k, c)$ for $c \in \left(\frac{(k-3)(k-4)}{(k-2)^2}, \left(\frac{k-3}{k-2}\right)^2\right]$, $k \ge 5$.

## 1. Primary Record & Precursor / Duplicate Citation Expansion (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`dmtcs.episciences.org/596`:** `HTTP 200`, `148,476` B, `has_erratum=false`.
- **`Crossref` (`10.46298/dmtcs.596`):** `HTTP 429` — stopped immediately (`scout-3` recorded `CR=0`).
- **`OpenCitations v2`:** `10.46298/dmtcs.596` -> `0`; `10.1007/978-3-642-16926-7_28` (*WG 2010*) -> `0`; `10.1016/j.ipl.2012.08.011` (*IPL 2012*) -> `0`; `10.1016/0304-3975(86)90184-2` (*Edwards 1986*) -> `68`.
- **`Semantic Scholar` (NEW discoveries beyond `scout-3`!):**
  - `DOI:10.46298/dmtcs.596`: `cc=0`.
  - **`DOI:10.1016/0304-3975(86)90184-2` (*Edwards 1986*):** `cc=112`, `112/112` retrieved — caught **`WG 2010`** (`10.1007/978-3-642-16926-7_28`), **`IPL 2012`** (`10.1016/j.ipl.2012.08.011`), and the **duplicate `S2` record of `dmtcs.596` (`CorpusId:2603325`)**!
  - **`CorpusId:2603325` (duplicate `dmtcs.596` record):** `cc=2` (`2/2` retrieved: `Quaddoura 2020`, `10.34028/iajit/17/2/14`, $P_8$-free incidence graph 2-colorability; `2014`, `10.2478/ausi-2014-0022`, vertex independence number of uniform hypergraphs — both distinct topics, unread full text disclosed as residual).
  - **`DOI:10.1007/978-3-642-16926-7_28` (*WG 2010* precursor):** `cc=3` (`3/3` retrieved: `arXiv:2401.17219` scanned below, self `CorpusId:2603325`, `IPL 2012`).
  - **`DOI:10.1016/j.ipl.2012.08.011` (*IPL 2012*):** `cc=3` (`3/3` retrieved: `arXiv:2401.17219` scanned below, `arXiv:1808.03888` scanned below + dup).

## 2. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"dmtcs.596" "hal-00980762" "Szyma" "25c^2" "strong 5-color"` | `18` lines across `9/746` files — all unrelated (Hunt–Szymanski LCS, Szymanski hypercube routing, `SzyMan1337`) |
| `arXiv API` | `all:"strong" AND all:"coloring" AND all:"3-uniform" AND all:"degree"`, `...colouring...`, `au:Szymanska AND all:hypergraph`, `all:"hypergraph" AND all:"minimum degree" AND all:"complexity" AND all:"coloring"`, `all:"hypergraph" AND all:"strong" AND all:"5-color"` | All `HTTP 200`; `2401.17219v4` (scanned below), `1609.03934v2` (linear cycles), `1007.1670v1` (dense graphs VC-dim), `3` Szymańska counting-matchings papers; `0` on `strong 5-color` |
| `lefttosolve.com` | `dmtcs.596`, `Szymanska hypergraph`, `strong coloring 3-uniform` | `0` relevant across all `3` queries |
| `hexagonmath.org` | `dmtcs.596`, `Szymanska`, `strong coloring hypergraph`, `3-uniform strong` | `0 / 0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `szymans\|dmtcs.?596\|strong.?color\|3-uniform` | `HTTP 200`, `0` hits |
| `Palomar` (`palomar_155.xml`) | `dmtcs.596`, `00980762`, `szymans`, `strong coloring`, `strong colouring` | `0` across all `5` terms |
| `isitsolved.com` (Sweep 155 local) | `dmtcs.596`, `00980762`, `szymans` | `0` hits |
| `Zenodo` | `"dmtcs.596"`, `"Szymanska" AND "hypergraph"`, `"strong coloring" AND "3-uniform"`, `"strong coloring" AND "minimum degree"` | `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` | `dmtcs.596`, `Szymanska hypergraph`, `strong coloring 3-uniform` | `5 (noise) / 0 / 5 (noise)` |
| `DataCite` | `"10.46298/dmtcs.596"`, `"hal-00980762"`, `"strong coloring" AND "3-uniform"`, `"Szymanska" AND "hypergraph"` | `0 / 0 / 1 (arXiv:2604.21551, scanned below) / st=-1 timeout` |
| `HAL` | `"dmtcs.596"`, `"strong coloring" AND hypergraph`, `"Szymanska" AND hypergraph` | `1 (self) / 1 (self) / 1 (self)` |
| `GitHub` issues | `"dmtcs.596"`, `"strong coloring" "3-uniform"`, `"Szymanska" "hypergraph"` | `1 (CCSDForge/episciences#1196 LaTeX zip bug) / 29 (inspected top hits: 1337#842 Blázsik–Lemons, fc#6249 Erdős #832) / 0` (`rem=7`) |

## 3. `PDFKit` Scans (`3` distinct OA PDFs, `52` pp., `126,450` Python chars / `131,981` UTF-8 B; `/tmp/szym_g2*` deleted)

| File | Pages | Python chars | UTF-8 Bytes | Hits & Verdict |
|---|---:|---:|---:|---|
| `arxiv_2401_17219.pdf` | 23 | 58,729 | 62,534 | `szyma=2` (bib `[75]` WG 2010 & `[76]` IPL 2012), `strong=0`, `25c2=0`. `Hom(P, α)` / Andrásfai–Erdős–Sós; clean. |
| `arxiv_2604_21551.pdf` | 24 | 59,927 | 61,479 | `szymansk=0`, `strong=13`, `25c2=0`, `np_comp=0`. Largest chromatic number of $F$-free hypergraphs; clean. |
| `arxiv_1808_03888.pdf` | 5 | 7,794 | 7,968 | `szyma=1` (bib `[14]` IPL 2012 only). Clean. |
| **Total (`3` PDFs)** | **52** | **126,450** | **131,981** | **All clean** |

## 4. Web Searches (`7` queries)

Queries run: `"Edyta Szymańska" "LNCS 6410" OR "WG 2010" "strong" "hypergraph" doi`, `"strong" "5-color" OR "k-color" "3-uniform hypergraph" "minimum degree" "NP-complete" OR "polynomial"`, `"11 - sqrt(21)" OR "25c^2 - 22c + 4" OR "0.25669" OR "2/9" "4/9" "hypergraph" "strong"`, `"The complexity of colouring problems on dense graphs" "Edwards" 1986 doi`, `"Szymańska" "strong coloring" "minimum degree" "hypergraph" "2014" OR "2015" OR "2016" OR "2020" OR "2024" OR "2025"`, `"978-3-642-16926-7" "Szymańska" OR "Szymanska" OR "2-Coloring"`, `"10.1016/0304-3975(86)90184-2" "strong" "hypergraph"`.

- Zero prior resolutions closing the $k = 5$ gap $(2/9, 4/9]$ or identifying $c_5^* = \frac{11 - \sqrt{21}}{25}$ found.

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `Crossref` returned `HTTP 429` on `10.46298/dmtcs.596` (stopped immediately; `scout-3` recorded `CR=0`).
2. `DataCite` query `"Szymanska" AND "hypergraph"` timed out (`st=-1`).
3. Unscanned items: `Quaddoura 2020` (`10.34028/iajit/17/2/14`, cited `CorpusId:2603325`; $P_8$-free 2-colorability), `2014` (`10.2478/ausi-2014-0022`; independence number), `IPL 2012` / `WG 2010` full texts (paywalled), `1609.03934v2` / `1007.1670v1`, remaining `26/29` GH hits on `"strong coloring" "3-uniform"`.
4. `DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar not bypassed.
5. `watch-2` is excluded from Gate 3 on this target.
