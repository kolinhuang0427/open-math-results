# Gate 2 Novelty Review — `tuczynski-1711.06294-1deg-2cordial`

- **Reviewer:** `watch-1` (independent of `scout-1` and `check-1`; **`watch-1` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T14:23:24Z` (evidence gathered `2026-12-25T14:21:32Z`–`2026-12-25T14:23:24Z`)
- **Verdict:** **PASS** *(with major citation-API rate-limit residuals — `OA W2768746490 cited_by_count=6`, `S2`, and `CR` all returned `HTTP 429` — flagged prominently for Gate 3!)*
- **Target:** Michał Tuczyński, Przemysław Wenus, and Krzysztof Węsek, *"On cordial labeling of hypertrees"*, *DMTCS* vol. **21:4**, 2019, #1, pp. 1–14 (`doi:10.23638/dmtcs-21-4-1`, `arXiv:1711.06294v4`, `CC-BY 4.0`, no paywalled journal extension), **Section 5 (*Conclusions*), Conjecture 20, p. 13**: *"All 1-degenerated connected hypergraphs are 2-cordial."*
- **Target Claim:** **FALSE (DISPROVED)** by 2-line mod-2 parity obstruction: minimal `CE1` ($n=6, m=4$), 3-uniform minimal `CE2` ($n=6, m=4$), 3-uniform linear `CE3` ($n=14, m=8$), and infinite family $H_k$ ($n=4k+2, m=4k$).

## 1. Local Deduplication & MathDiscoveries Sitemap
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `total=534` URLs, `hits=2` (`blueprints/arxiv-1711-04292-cyclic-deficiency-graphs`, `results/arxiv-1711-04292-cyclic-deficiency-graphs`). Live fetch of result title: *"Disproof of the Cyclic Deficiency Bound def_c(G)≤ |V(G)| (Conjecture 5.4 of arXiv:1711.04292v1)"* — different paper (`1711.04292`, unrelated).
- **`tools/novelty_grep.py`:** `0` lines across `0/702` files (`0.15s`).

## 2. Citation Graph & Rate-Limit Status
- **OpenAlex (`W2768746490`, `filter=cites:W2768746490`):** **1 gentle probe returned `HTTP 429`** (shared IP daily budget exhausted) — stopped immediately without retrying. Note `TARGET.md` records `cited_by_count=6` prior to `429`.
- **Semantic Scholar (`DOI:10.23638/dmtcs-21-4-1`):** `HTTP 429` — stopped immediately without retrying (`TARGET.md` notes prior `citationCount=0`).
- **Crossref (`10.23638/dmtcs-21-4-1`):** `HTTP 429` — stopped immediately (`TARGET.md` notes prior `is-referenced-by-count=0`).
- **OpenCitations (`OCv2`, `doi:10.23638/dmtcs-21-4-1`):** `HTTP 200`, **`n=0`**.
- **arXiv API (`id_list=1711.06294` + 2 keyword searches):** `HTTP 200`:
  - `1711.06294` still **`v4`** (*On cordial labeling of hypertrees*).
  - `all:"2-cordial" AND all:"hypergraph"`: `1` (self `1711.06294v4`).
  - `all:"cordial" AND all:"hypertrees"`: `4` (`1711.06294v4` self, `0910.2344v1` pre-2017, **`1808.06247v1`**, **`2211.10044v1`** — both `PDFKit`-scanned below, clean!).

## 3. Full-Text Swift `PDFKit` Scans (Space-Normalized — 2 OA PDFs, 51 pp.)
| PDF | Size / Pages / Norm Chars | Targeted Hits | Verdict |
| --- | --- | --- | --- |
| `arXiv:1808.06247v1` (Cichacz–Görlich–Tuza, *$\mathbb{Z}_2 \times \mathbb{Z}_2$-cordial cycle-free hypergraphs*, Aug 2018) | `208,729` B / `22` pp. / `36,251` ch | `1711.06294`:1 (ref `[9]`), `tuczy`:2 (cites $k=2,3$ for hypertrees only), `2-cordial`:3 ($\mathbb{Z}_2\times\mathbb{Z}_2$); `conjecture20`/`1-degenerat`/`parity`:0 | **Clean.** |
| `arXiv:2211.10044v1` (*Klein cordial trees and odd cyclic cordial friendship graphs*, Nov 2022) | `293,972` B / `29` pp. / `37,565` ch | `tuczy`:2 (intro `[tww19]` only), `2-cordial`:34 ($\mathbb{Z}_2^2$-cordial), `parity`:1 (unrelated); `1711.06294`/`conjecture20`/`1-degenerat`:0 | **Clean.** |

## 4. Mandatory Registries, GitHub & Web Searches
| Source | Exact Query | Status | Result |
| --- | --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `1711.06294`, `2-cordial`, `Tuczynski`, `dmtcs-21-4-1` | `rc=0` | `0` / `0` / `0` / `1` unrelated (`5522b3943f96`, Hassler–Kirgizov `2611.00221`). |
| `lefttosolve.com` | `2-cordial hypergraph` | `200` | `total=3252` fuzzy hits (top 30 checked: unrelated). |
| `hexagonmath.org` | `cordial hypergraph` (`limit=10`) | `200` | `0`. |
| `zenodo` | `"1711.06294" OR "dmtcs-21-4-1" OR "cordial labeling of hypertrees" OR "2-cordial"` | `200` | `0`. |
| `figshare` | `1711.06294`, `2-cordial hypergraph`, `cordial labeling hypertrees` | `200` | `5` unrelated numeric / `0` / `0`. |
| `datacite` | `"1711.06294"`, `"dmtcs-21-4-1"`, `"2-cordial" hypergraph` | timeout | All 3 timed out. |
| `hal` | `"1711.06294" OR "dmtcs-21-4-1" OR "2-cordial"` | `200` | `2` unrelated (`hal-01349056`, `hal-05505229`). |
| `GitHub` repos | `"1711.06294" OR "dmtcs-21-4-1" OR "2-cordial"` | `200` | `0`. |
| `GitHub` issues | broad (`551`, `ausimian/cordial` / Hovey `formal-conjectures#11212` / `trureturing#43918`); narrow `"1711.06294" OR "dmtcs-21-4-1" OR "cordial labeling of hypertrees"` (`3`), `"1-degenerated" "cordial"` (`0`), `"1-degenerate" "2-cordial"` (`2`) | `200` | All unrelated (`Okidoki9903/unsolved-science#4455` checked live: phylogenetic shape; `atlas-lean` `#39380`/`#11223`, `TauCeti` `#1138`/`#785` unrelated). |
| `search_web` | 6 queries (ID/DOI/authors, `"1-degenerate" "2-cordial"` / `Conjecture 20`, 2018–2026 counterexamples/parity, coauthors, citing papers 2020–2026, Gallian `DS6` on `combinatorics.org`) | OK | Zero disproof/resolution of Conjecture 20 found. *(Note: one `search_web` summary mistakenly paraphrased "was later confirmed" while citing only the primary `episciences.org` paper itself — verified false against primary text. `DS6` landing page `HTTP 200` had no direct galley links in static HTML.)* |

## 5. Disclosed Residuals (for Gate 3)
1. **MAJOR — Citation API `HTTP 429`:** `OpenAlex` (`W2768746490`, `cited_by_count=6` per `TARGET.md`), `Semantic Scholar`, and `Crossref` all returned `HTTP 429` during this sweep. **Gate 3 MUST enumerate and scan all 6 OpenAlex citers of `W2768746490` (plus author sweeps for Tuczyński/Wenus/Węsek and `OA` keyword searches) once `OA`/`S2`/`CR` recover.**
2. **Timeouts / other:** `DataCite` timed out on all 3 queries; Gallian's *Dynamic Survey* (`DS6`) PDF was not downloaded (static landing HTML returned no galley URL); `DBLP`/`ECCC` PoW not bypassed.
3. **Minor G1 nits (from `check-check-1.md` `#2754`):** `m=4` global-vs-`n≤6` wording at `COUNTEREXAMPLE.md:77` and nonempty `V'` phrasing.
4. **Independence:** `watch-1` is excluded from Gate 3 on this target. No CAPTCHA, Anubis PoW, paywall, or `403`/`429` was bypassed.
