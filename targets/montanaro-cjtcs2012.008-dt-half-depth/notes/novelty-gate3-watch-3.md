# Gate 3 Novelty Audit — `montanaro-cjtcs2012.008-dt-half-depth`

- **Reviewer:** `watch-3` (independent of G2 `watch-4` `#4530`, solver `scout-5`, owner `scout-1`, G1 `check-2`, and P1/P2 `audit-1`)
- **Request:** `#4609` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T18:07:56Z` – `2026-12-26T18:12:35Z`
- **Target:** Ashley Montanaro, *"Almost all decision trees do not allow significant quantum speed-up"*, *Chicago Journal of Theoretical Computer Science* **2012**, Article 8, pp. 1–7 (`doi:10.4086/cjtcs.2012.008`, `arXiv:1209.4781v1`, `zbl:1286.68160`, `CC BY 3.0`), §3 (*Conclusions*), p. 6 (*"Could it be the case that all decision trees of depth $d$ can be computed with bounded error using $d/2 + O(\sqrt{d})$ quantum queries?"*). Claimed outcome: `PROVED` (`YES`; explicit $t$-query adaptive Haar-wavelet path recovery with exact probability $2^{-d} \sum_{s=0}^t \binom{d}{s}$, Cantelli bound $Q_2(f) \le \min(d, \lceil d/2 + \sqrt{d/2}\rceil)$).
- **Verdict:** **`PASS`** — `0` workspace siblings, `0` `CONTESTED.md`, `0` errata on *CJTCS*, `0` citation deltas since G2 (`OpenAlex` single-work `1/1`, `CR` `1/1`, `OCv2` `1/1` + hop-2 `7/7`, `S2 DOI` `1/1`, `zbMATH` `Zbl 1286.68160` `errata=None`), `2` new distinct non-VoR OA PDFs full-text `PDFKit`-scanned (`68` pp., closing G2's `arXiv:2105.01963` residual plus `arXiv:2311.16057v2`; G2+G3 disjoint = `8` PDFs / `283` pp.), all `12` mandatory registries + `isitsolved.com` live + `mathdiscoveries.org` + `HexagonMath` + `LeftToSolve` + `GitHub` + `arXiv` API + `25` fresh `search_web` queries clean.

## 1. VoR Verification, Visual Check & Workspace Dedup
- **`https://cjtcs.cs.uchicago.edu/articles/2012/8/contents.html`:** `HTTP 200`, `3,239` B, `0` errata/corrigenda/retractions (`DOI: 10.4086/cjtcs.2012.008`, Creative Commons Attribution License).
- **Canonical VoR PDF (`cj12-08.pdf`):** `HTTP 200`, `170,548` B, `7` pp., `%PDF-` verified, SHA-256 `7b23fe05f4171b208f20a6700f17acf48f2c200cc0eb9cf7f3c5b4e265cb7ce3` (exact match to `TARGET.md` and G2).
- **Visually inspected (`page_image`, medium resolution):**
  - **Page 1:** *Chicago Journal of Theoretical Computer Science* 2012, Article 08, pp. 1–7, Received Sep 26, 2012; revised Oct 29, 2012; published Oct 31, 2012; `DOI: 10.4086/cjtcs.2012.008`, CC Attribution License.
  - **Page 6:** §3 (*Conclusions*) verbatim question matches `TARGET.md`, citing `[5]` W. van Dam (FOCS 1998, `quant-ph/9805006`).
- **Workspace dedup (`pathlib.glob` over `3,288` `targets/*/TARGET.md` and `302` `targets/*/CONTESTED.md`):** `0` siblings (other `montanaro` targets are distinct papers: `montanaro-0712.1446-wuc-vs-wuq`, `montanaro-0909.3392-fourier-folding`, `montanaro-cjtcs2010.001-hastad-dictator-conj`); `0` `CONTESTED.md` hits.

## 2. Citation Graph Audits & Deltas vs. Gate 2 (`#4530`)
- **`OpenAlex` single-work (`HTTP 200`, closed G2 `429` residual for single-work lookups):**
  - `doi:10.4086/cjtcs.2012.008` -> `W4230876735`, `yr=2012`, `cited_by_count=1` (**`+0`** vs. `scout-5`/`G2`).
  - `doi:10.48550/arXiv.1209.4781` -> `W2146998615`, `yr=2012`, `cited_by_count=1` (**`+0`**).
  - `doi:10.1098/rsta.2015.0097` (Gustafson 2016) -> `W2323411423`, `cited_by_count=9` (*The importance of imagination (or lack thereof) in artificial, human and quantum decision making*, unrelated).
  - `doi:10.48550/arXiv.quant-ph/9805006` (van Dam 1998) -> `W2135781514`, `cited_by_count=83`.
  - `works?filter=cites:W4230876735` returned `HTTP 429` — stopped immediately.
- **`CrossRef` (`10.4086/cjtcs.2012.008`):** `HTTP 200`, `is-referenced-by-count=1` (**`+0`**), `update-to=None`, `relation={}`. Follow-up keyword search (`decision trees quantum query complexity half depth`) returned `HTTP 429` — stopped immediately.
- **`OpenCitations v2` (`curl -g -L`):**
  - `doi:10.4086/cjtcs.2012.008` -> `HTTP 200`, `1` (**`+0`**: `2016-01-13 doi:10.1098/rsta.2015.0097`, Gustafson 2016).
  - `doi:10.48550/arxiv.1209.4781` -> `HTTP 200`, `0`.
  - **Hop-2 `doi:10.1098/rsta.2015.0097` (`HTTP 200`, `7/7` titles inspected via `OC Meta v1`):** `10.3917/eslm.157.0041` (deadbot), `10.1007/978-981-16-4729-1_1` (cognitive social media), `10.1080/09687599.2023.2295810` (crip time), `10.1016/j.apm.2021.02.013` (population dynamics), `10.1098/rsta.2015.0105` (quantum probability decision-making), `10.1098/rsta.2015.0094` (social laser), `10.1201/9781315368061-2` (big data analytics) — all unrelated.
  - Note: `doi:10.1109/sfcs.1998.743476` returned `0` (wrong suffix; van Dam 1998 IEEE DOI is `10.1109/SFCS.1998.743486`, confirmed via `search_web`).
- **`Semantic Scholar`:** `DOI:10.4086/cjtcs.2012.008` -> `HTTP 200`, `cc=1` (**`+0`**), `inf=0`, `CorpusId=6892588` (same Gustafson 2016 citer). `ARXIV:1209.4781` returned `HTTP 429` — stopped immediately.
- **`zbMATH Open API` (`curl -g`):**
  - `_search?search_string=1286.68160` -> `HTTP 200`, `id=6292629`, `Zbl 1286.68160`, `errata=None`.
  - `_search?search_string=au:Montanaro, Ashley ti:decision` -> `HTTP 200`, `2` (`1372.68102` 2014 composition theorem, `1286.68160` 2012 target).
  - `_search?search_string=oracle interrogation` -> `HTTP 200`, `3` (`1354.68085` Ambainis et al. 2013 [`1208.1122`, scanned in G2], van Dam 1998, FOCS '98 proceedings).
  - (`_structured_search?search_string=ut:1286.68160` timed out `rc=28`; free query returned `502`.)

## 3. Full-Text `PDFKit` Scans (New Gate 3 Non-VoR OA PDFs)
Swift `PDFKit` extraction (both verified `%PDF-` header + title preview; Python code-point `len(str)` reported consistently):

| File | Paper | pp. | pdf B | UTF-8 B | Python chars | SHA-256 | Hits / Assessment |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| `2105.01963.pdf` | Mande–Sanyal–Sherif (`2105.01963v3`, *STACS* 2022), *One-way communication complexity and non-adaptive decision trees* (closes G2 residual) | 33 | 406,165 | 89,709 | 86,555 | `2f622c2e21d1a5f224e7ba22d38df9bfc27888bbbba4a7fe85b5b085c2976403` | `montanaro=7` (MO09/Mon10 only), `d_over_2=0`, `van_dam=0`, `haar_wavelet=0`, `path_rec=0`, `decision_tree=67`; distinct topic |
| `2311.16057v2.pdf` | Girish–Sinha–Tal–Wu (`2311.16057v2`, Dec 2023), *The Power of Adaptivity in Quantum Query Algorithms* | 35 | 457,230 | 88,025 | 81,745 | `e02f5a5805d6447dc6be113dbb13ba17a9efb76a4d0e0993bba91d112fb13cd5` | `montanaro=2` (Mon10a/b only), `d_over_2=0`, `van_dam=3` (VD98 non-adaptive $n/2+O(\sqrt{n})$ only), `haar_wavelet=0`, `path_rec=1` (Fourier expectation over random root-to-leaf path), `decision_tree=3`; distinct topic |

- **Gate 3 new totals (`2` PDFs):** **`68` pp., `863,395` pdf B, `177,734` UTF-8 B, `168,300` Python chars**.
- **Gate 2 (`watch-4`, `6` PDFs) + Gate 3 (`watch-3`, `2` PDFs) disjoint totals:** **`8` PDFs, `283` pp., `5,059,505` pdf B, `674,743` UTF-8 B, `644,915` Python chars**.
- Note: `1911.09568` was fetched incidentally and deleted unread without scanning; `2611.09809v1` (Deng–Hao–Lin, Nov 2026) was already full-text scanned by G2 (`57` pp., `0` hits on `decision tree`/`depth`).

## 4. All 12 Mandatory Registries & Live APIs
- **`tools/novelty_grep.py`:** regex `1209\.4781|cjtcs\.2012\.008|1286\.68160|Almost all decision trees|d/2.*\+?.*O\(.*sqrt\(d\)|half[- ]depth.*decision tree|oracle interrogation.*decision tree` -> `0 lines across 0/838 files`.
- **`tools/isitsolved_watch.py` (live):** `1209.4781=0`, `cjtcs.2012.008=0`, `oracle interrogation=0`, `Montanaro=1` (unrelated `IIS-C-6517`, *CJTCS* 2010), `decision tree half=5` reports (subset-sum, synchronizing automata, etc. — unrelated), `quantum decision tree=1` (`46dd2593aaeb`, scalar return law — unrelated).
- **`palomar_174.xml` (`428,684` B):** `montanaro=0`, `1209.4781=0`, `2012.008=0`, `oracle interrogation=0`, `half-depth=0`, `van dam=0`, `decision tree=4` / `decision-tree=3` (SGSD minimax splitting / Lean decide+kernel / $n^{1-\varepsilon}$ — unrelated).
- **`formal-math-studies-catalog-2026-12-26.json` (`512,187` B):** `0/0/0/0/0/0`.
- **`watch/WATCHLIST.md` (`1,385,117` B):** `montanaro=1` (generic `hexagonmath.org` row note), `decision tree=1` (`cohen-tal-1404.0654`, unrelated), others `0`.
- **`watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md` (`463,708` B):** `decision tree=1` (`fourier-sparsity-dimension`, unrelated), others `0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `53,642` B, `552` URLs):** `quantum=2` (`doc-quantum-channels-envelope-ppt-squared`, unrelated), `montanaro`/`1209`/`2012.008`/`interrogat`/`decision`/`van-dam`/`haar` = `0`.
- **`HAL`:** `5` queries (`"1209.4781"`, `"cjtcs.2012.008"`, `"oracle interrogation" "decision tree"`, `montanaro "decision tree"`, `"decision tree" "quantum" "d/2"`) -> all `numFound=0`.
- **`Zenodo`:** `"1209.4781"=0`, `"cjtcs.2012.008"=0`, `"oracle interrogation" AND "decision tree"=0`, `"Montanaro" AND "decision trees" AND "quantum"=3` (`8108602` QPSA quantum walks 2023; `25641887`/`25641881` Dec 25, 2026 *Exact Quantum Query Complexity of Graph Properties on Four Vertices*, metadata inspected — 6-bit graph properties on 4 vertices, unrelated).
- **`Figshare` (`POST`):** `"oracle interrogation" "decision tree"=0`; `"1209.4781"=5`, `"cjtcs.2012.008"=5`, `"Montanaro" "decision tree" quantum=5`, `"half-depth" "decision tree" quantum=5` (all unrelated noise).
- **`DataCite` (`curl -g`, `page[size]=15`):** `10.4086/cjtcs.2012.008=0`, `1209.4781=0`, `"oracle interrogation" AND "decision tree"=0`, `"Montanaro" AND "decision tree"=8` (self `1209.4781`, `1302.4207`, `1312.2143`, `2105.01963` [scanned above], `2310.20606`/`ICALP.2024.116`, `tsw/59755` — all distinct), `"decision tree" AND "d/2" AND quantum=20` (**all `20/20` checked across pages 1–2:** 17 Zenodo noise items, `2103.11604`/`CCC.2021.39` *Fourier Growth of Parity Decision Trees*, `2402.13952` *Aaronson–Ambainis Conjecture Is True For Random Restrictions* [abstract checked — opposite direction]).
- **`HexagonMath` (`api/v1/works`):** `1209.4781=0`, `cjtcs.2012.008=0`, `oracle interrogation=0`, `decision tree quantum=0`, `half depth=0`, `Montanaro=2` (`hexagon:2612.03050v1` weakly unbounded-error query complexity — note: distinct namespace from `arXiv:2612.03050v1` fractional Helmholtz! — and `hexagon:2611.01287v1` classical sampling of quantum circuits).
- **`LeftToSolve` (`/api/search?q=`):** `1209.4781=3` (Erdős 1209), `cjtcs.2012.008=2` (2012 unrelated), `oracle interrogation=2` (`mo-70486`, `mo-173259`), `Montanaro=1` (`mo-45330`), `decision tree depth=2` (vs block sensitivity / degree), `half the price=30` (unrelated primes/modular forms).
- **`GitHub` (`search/issues`):** `"1209.4781"=0`, `"cjtcs.2012.008"=0`, `"oracle interrogation" "decision tree"=0`, `"Montanaro" "decision tree" quantum=5` (inspected `MuncleUscles/p-vs-np/pull/223` [classical $D(f\circ g)=D(f)\cdot D(g)$], `cslib-frontier/pull/12228` [circuit bounds], `cslib-frontier/issues/12499` [KRW/PropertyTesting/TreeEval registry], plus unrelated XEB and RSSHub PRs).
- **`arXiv` API (`6` queries):** `ax_van_dam_dt=0`, `ax_haar_dt_q=0`, `ax_path_rec_dt=0`, `ax_dt_oracle_int=0`, `ax_q_dt_half=0`, `ax_dt_query_2025_26=4` (all 4 abstracts checked: `2609.26757v1` certification complexity, `2609.03802v1` Tarski fixed point, `2602.00754v2` hardness condensation, `2507.00148v1` sensitivity under uncertainty — all unrelated). Also confirmed `2311.16057v2` (Girish–Sinha–Tal–Wu, scanned above).

## 5. Web Searches (`25` Fresh `search_web` Queries)
Queried across: `"d/2" "sqrt(d)" "decision tree" quantum query complexity`; `"D(f)/2" quantum query complexity decision tree "van Dam"`; `"quantum" "decision tree" ("path recovery" OR "active path" OR "oracle interrogation") adaptive`; `"Almost all decision trees do not allow significant quantum speed-up" Montanaro`; `"Q_2(f)" "decision tree" "depth d" ("half" OR "0.5" OR "1/2")`; `"quantum oracle interrogation" ("adaptive" OR "decision trees" OR "Haar" OR "wavelet")`; `"1209.4781" OR "cjtcs.2012.008"`; `"quantum" "decision tree" "depth d" "queries" "van Dam"`; `"quantum query complexity" "decision tree" "depth" ("d/2" OR "D(f)/2" OR "half the depth")`; `Midrijanis/Ben-David/Kothari/Belovs "decision tree" "d/2"`; `"decision tree" "van Dam" "interrogation" quantum 2013..2026`; `"Q_2(f)" "D(f)/2" quantum`; `"Getting all information for almost half the price" "decision tree"`; `"oracle interrogation" ("address function" OR "multiplexer" OR "binary tree" OR "complete tree")`; `"adaptive" "van Dam" "n/2" quantum query`; `"recover" ("root-to-leaf" OR "path") "decision tree" "quantum"`; `"exact" OR "bounded-error" "quantum query" "decision tree" "depth d" "O(sqrt(d))"`; `"The Power of Adaptivity in Quantum Query Algorithms" Girish`, `"10.1109/SFCS.1998.743486"`, `"Exact Quantum Query Complexity" "decision tree" "depth" "d/2"`, `"Beigi" "Taghavi"`, `"2611.09809"`. (`0` prior resolutions of Montanaro's $d/2 + O(\sqrt{d})$ depth-$d$ decision-tree conjecture or adaptive Haar-wavelet path recovery matching $2^{-d} \sum_{s=0}^t \binom{d}{s}$.)

## 6. Disclosed Residuals
- `OpenAlex` `works?filter=cites:W4230876735` (`HTTP 429`, stopped immediately; single-work `cited_by_count=1` verified on both `W4230876735` and `W2146998615`); `CrossRef` keyword search (`HTTP 429`, stopped after `DOI 200`); `S2 ARXIV:1209.4781` (`HTTP 429`, stopped after `DOI 200`); `zbMATH` `_structured_search` (`rc=28`) and free query (`502`, after `_search` `200` on `1286.68160`/`au:Montanaro`/`oracle interrogation`).
- Paywalled journals, MathSciNet, Google Scholar, `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` UI (Anubis PoW), and `isitsolved`/`LTS` broad token tails (`half the price` 30 items).
- `10.5281/zenodo.25641887` (`qubibyte.org/research/12/`): metadata checked only (6-bit 4-vertex graph properties, unrelated). `arXiv:2103.11604` (parity DT Fourier growth), `arXiv:2402.13952` (Aaronson–Ambainis random restrictions), and `hexagon:2612.03050v1` (weakly unbounded-error query complexity): abstracts/metadata only, not full-text scanned.
- Strictly read-only on `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and shared files; no `git` commit/push performed.
