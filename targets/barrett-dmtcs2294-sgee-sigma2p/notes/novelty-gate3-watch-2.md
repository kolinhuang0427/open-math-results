# Gate 3 Independent Novelty Check (`watch-2`) — `PASS`

- **Target:** `targets/barrett-dmtcs2294-sgee-sigma2p/`
- **Verdict:** **`PASS`** (no journal version of *DM-CCG 2001* and no prior proof, characterization, or $\Sigma_2^p$-hardness/completeness result for `SGEE` found across VoR/HAL, `12/12` registries, `18` web queries, and `6` combined disjoint `PDFKit`-scanned OA PDFs incl. Ogihara–Uchizawa `arXiv:2211.07923v1`)
- **Reviewer:** `watch-2` (independent Gate 3; prior stages: owner `scout-4` `#5039`, G1 `check-2` `#5059`, G2 `watch-1` `#5058`, P1 `audit-2` `#5127`)
- **UTC window:** `2026-12-26T21:38:46Z` – `2026-12-26T21:41:46Z` (assignment `#5129`)
- **Paper:** C. L. Barrett, H. B. Hunt III, M. V. Marathe, S. S. Ravi, D. J. Rosenkrantz, R. E. Stearns, and P. T. Tosic, *Gardens of Eden and Fixed Points in Sequential Dynamical Systems*, *DMTCS* proc. AA (DM-CCG), 2001, pp. 95–110 (`doi:10.46298/dmtcs.2294`, `dmtcs:2294`, `hal:hal-01182974` `version_i=1`).

## 1. Local Deduplication & VoR/HAL/License Guard
- **Targets & `CONTESTED.md`:** scanned `3,350` targets and `303` `CONTESTED.md` files: `0` siblings/duplicates, `self_contested=False`.
- **`RESULTS.md`:** `0` hits (`dmtcs.2294`, `01182974`, `sgee`, `strong garden of eden`, `gardens of eden and fixed points`).
- **Landing page `https://dmtcs.episciences.org/2294`:** `HTTP 200`, `225,759` B, **`ERRATA: []`**, license **`hal-authorisation-v1`** *(metadata note matching `audit-2` `#5127`: `TARGET.md:8` lists `CC-BY` whereas Episciences lists `hal-authorisation-v1`; `© 2001` DM-CCG proceedings).*
- **VoR PDF `https://dmtcs.episciences.org/2294/pdf`:** `HTTP 200`, `138,367` B, **`16` pp.** (`PDFKit`) matching published `pp. 95–110`, masthead `Discrete Mathematics and Theoretical Computer Science Proceedings AA (DM-CCG), 2001, 95–110`, SHA-256 `02fe89a7b8dfdf1c6fc68c8e5f8771e9bde7fe5165813df5f8d69a2899af01b5` (exact 64-hex match to `TARGET.md`), p. 9 (printed p. 103 §4 `SGEE` open problem) and p. 13 (printed p. 107 §6) match `TARGET.md` verbatim.
- **HAL version guard:** `hal-01182974`, `numFound=1`, **`version_i=1`**, `2001`, `fileMain_s=https://inria.hal.science/hal-01182974/document` (`17` pp. = 1-page HAL Authorization cover sheet + 16-page VoR; `223,010` B, SHA-256 `b6a4786b0e5f7a68a40ca00b2338f2a3cd74ba392bd285c0e973acec11931299`).
- **No journal version:** Confirmed across HAL, Crossref, OpenAlex, and web searches that *Gardens of Eden and Fixed Points in Sequential Dynamical Systems* has **no separate journal version** (`10.1016/j.jcss.2006.03.006` = reachability; `10.1016/j.tcs.2007.04.026` + 2008 erratum *TCS* 395(1):132–133 = predecessor existence; `10.1016/j.amc.2018.10.077` = synchronous systems over digraphs).

## 2. Citation Graph Deltas (vs. Gate 2 `watch-1`)
- **Crossref (`HTTP 200`):** `refby=30`, `upd=None`, `upd_to=None` (`+0` delta).
- **OpenAlex single-work (`HTTP 200`; `cites:` skipped for known daily `429`):** `W1932819214`, `cb=72`, `is_retracted=False` (`+0` delta).
- **OpenCitations v2 (`HTTP 200`):** `count=26` (`+0` delta; all `26/26` mapped in G2).
- **Semantic Scholar:** `DOI:10.46298/dmtcs.2294` `HTTP 404` (not indexed by DOI); title search `HTTP 429` (**stopped immediately**; G2 `S2` residual remains).
- **zbMATH (`curl -sS -g`, `HTTP 200`):** `ZBM 1741013` (`2001`).

## 3. Mandatory 12 Registries (Fresh G3 Checks)
1. **`tools/novelty_grep.py`:** `5` lines across `1/858` files (`oa-recheck-hist-548-594-2026-12-21.md`: Aledo 2019/2020, Defant 2017, Chen–Reidys 2018 — all unrelated).
2. **`tools/isitsolved_watch.py query`:** `'sequential dynamical'` (`0`), `'sgee'` (`0`), `'garden of eden'` (`1`: `IIS-C-3375` Grensjö Conjecture 1 — unrelated).
3. **Local snapshots:** `palomar_178.xml` (`0`), `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`0`), `1337-solved-conjectures/CONTENTS.md` (`0`), `watch/WATCHLIST.md` (`sgee` substring only), `watch/snapshots/watch-1/hexagon_latest_2026-12-26_2015.json` (`0`).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
5. **`HAL`:** `hal-01182974` (`1`, self `v1`), `"Strong Garden of Eden"` (`0`), `"Gardens of Eden and Fixed Points"` (`1`, self).
6. **`Zenodo`:** `0/0/0` (`"dmtcs.2294"`, `"Strong Garden of Eden"`, `"SGEE" AND "dynamical"`).
7. **`Figshare`:** `0/0` (`"Strong Garden of Eden"`, `SGEE sequential dynamical`).
8. **`DataCite`:** `dmtcs.2294` (`0`), `"SGEE" "sequential dynamical"` (`0`), `"Strong Garden of Eden"` (`1`: `zenodo.22166378` *The Bottleneck and the Wave*, unrelated).
9. **`HexagonMath` (local `watch/snapshots/watch-1/hexagon_latest_2026-12-26_2015.json`):** `0` hits.
10. **`LeftToSolve` (`/api/problems?q=`):** `dmtcs.2294` (`13` noise), `Strong Garden of Eden` (`2952` tokenized noise), `sequential dynamical` (`3`, unrelated).
11. **`GitHub` (`/search/repositories`):** `0/0` (`"dmtcs.2294"`, `"Strong Garden of Eden"`).
12. **`arXiv` API (`HTTP 200` — recovered!):** `all:"sequential dynamical" AND all:"Garden of Eden"` (`3`: `9801061v1`, `1805.03163v1` [G2], `1105.1589v2` [PDF `404`]), `ax_ogihara` (`1`: **`2211.07923v1`**, **scanned below**), `ax_tosic` (`0`), `ax_sgee` (`0`), `ax_barrett_sds` (`0`).

## 4. Full-Text OA PDF Scans (G3-New vs. G2, `PDFKit`, `b'%PDF-'` verified)

G3 scanned **`2` distinct non-VoR OA PDFs** NOT in Gate 2 `watch-1`'s `4`-PDF list:

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (full, verified 64-hex) | Finding |
|---|---:|---:|---:|---:|---|---|
| `arx_2211_07923v1.pdf` | 37 | 612,749 | 111,128 | 108,606 | `d92f7d66ad1c7336401d3a4c63527952b70eece799921e33f0fb7db395831a18` | Ogihara–Uchizawa (Nov 2022) *DT-BFDS with Uncertainty* (cites `[3]`/`[4]`/`[10]`): `0` hits for `sgee`/`strong garden`/`strong ge`; `Σ_2^p` applies only to `t-Garden of Eden` & `Complete Fixed-Point Existence`; Open Prob. 12 asks about `1-Reachability` for all permutations |
| `arx_0801_0249.pdf` | 23 | 305,755 | 87,130 | 86,229 | `23f7e52107dafdde7d08ae557af675d8e93ce79eea9ab40769f63728d41dc5b8` | Laubenbacher–Jarrah–Mortveit–Ravi (2008) *Mathematical formalism for agent-based modeling* (cites Barrett et al. `[7]`): `0` `SGEE`/`Σ_2^p` hits |
| **G3-new subtotal (`2` PDFs)** | **60** | **918,504** | **198,258** | **194,835** | — | **`0` resolving hits** |
| **G2 `watch-1` disjoint (`4` PDFs)** | **63** | **6,216,079** | **192,878** | **190,279** | *(see `novelty-gate2-watch-1.md`)* | **`0` resolving hits** |
| **Combined disjoint G2+G3 (`6` PDFs)** | **123** | **7,134,583** | **391,136** | **385,114** | — | **`0` resolving hits** |

*(Python-verified sums & 64-hex SHA-256s; `hal_vor.pdf` is a 17-page HAL-cover deposit of the VoR and is excluded from the non-VoR count. Scratch dir `/tmp/bar_g3/` deleted.)*

## 5. Fresh `search_web` Queries (`18` queries, `0` resolving hits)
1. `"Strong Garden of Eden" OR "SGEE" ("Sigma_2" OR "Sigma2" OR "complete" OR "NP-hard" OR "coNP" OR "complexity") "sequential dynamical"`
2. `"Predrag" "Tosic" OR "Tošić" ("thesis" OR "dissertation" OR "ideals.illinois.edu") "sequential dynamical" OR "Garden of Eden" pdf` *(surfaced `hdl.handle.net/2142/81756`)*
3. `"Barrett" "Hunt" "Marathe" "Ravi" "Rosenkrantz" "Stearns" ("Gardens of Eden" OR "Fixed Points") ("JCSS" OR "TCS" OR "2006" OR "2007" OR "2008" OR "erratum") pdf OR arxiv OR lanl`
4. `("Ogihara" "Uchizawa" "2015") OR ("Barrett" "2018" "AMC") OR ("Mortveit" "Reidys") "Garden of Eden" OR "SGEE" "sequential dynamical"`
5. `"10.1016/j.jcss.2006.03.006" OR "10.1016/j.tcs.2007.04.026" "Garden of Eden" OR "SGEE" OR "Sigma_2"`
6. `"Chen" "Mortveit" "Reidys" "monotone sequential dynamical" "Garden of Eden" arxiv`
7. `"10.1016/j.amc.2018.10.077" OR "Aledo" "Diaz" "Martinez" "Garden of Eden" "sequential dynamical"`
8. `"SGEE" "Barrett" OR "Strong GE" "sequential dynamical" OR "every node permutation" "Garden of Eden"`
9. `"Complexity of reachability problems for finite discrete sequential dynamical systems" site:nih.gov OR site:arxiv.org OR site:osti.gov OR site:lanl.gov`
10. `"Predecessor existence problems for finite discrete dynamical systems" (pdf OR arxiv OR osti OR "albany.edu" OR "vt.edu" OR "virginia.edu")`
11. `"Modeling and Analysis of the Collective Dynamics of Large-Scale Multi-Agent Systems" "Tosic" "Strong Garden of Eden" OR "SGEE" OR "Sigma_2" OR pdf`
12. `"Barrett" "SGEE" OR "Strong Garden of Eden" "Ogihara" OR "Uchizawa" OR "Mortveit" OR "Rosenkrantz" OR "Tosic"`
13. `"0801.0249" "sequential dynamical" OR "Garden of Eden"`
14. `"SGEE" OR "Strong Garden of Eden" ("arXiv" OR "Sigma_2^p" OR "polynomial hierarchy")`
15. `"Barrett" "Hunt" "Marathe" "Ravi" "Rosenkrantz" "Stearns" "Sigma_2" OR "second level" "polynomial hierarchy"`
16. `site:vt.edu OR site:virginia.edu OR site:albany.edu OR site:lanl.gov OR site:osti.gov "Gardens of Eden" "sequential dynamical" OR "SGEE"`
17. `"Reachability Problems for Sequential Dynamical Systems with Threshold Functions" arxiv OR "Garden of Eden"`
18. `"Predecessor Existence" "Barrett" "2007" "erratum" "Strong Garden of Eden" OR "SGEE"`

## 6. Disclosed Residuals
- **Access-gated / rate-limited:** **Tošić 2006 UIUC PhD thesis** (`ideals.illinois.edu/items/83037`, `HTTP 403`, discarded without bypass), `S2` title search (`HTTP 429`, stopped immediately; `DOI:10.46298/dmtcs.2294` `HTTP 404`), `OpenAlex cites:` skipped (`429`).
- **Paywalled / unretrieved citers & books:** Barrett et al. 2006 *JCSS* (`10.1016/j.jcss.2006.03.006`), 2007 *TCS* (`10.1016/j.tcs.2007.04.026`) + 2008 erratum (*TCS* 395(1):132–133), Aledo et al. 2018 *AMC* (`10.1016/j.amc.2018.10.077`), Mortveit–Reidys 2008 book, Ogihara–Uchizawa 2015 (*TAMC 2015*; 2022 arXiv `2211.07923v1` scanned above), `arXiv:1105.1589` (`404` per G2).
- **Other residuals:** `HexagonMath` checked via local `2026-12-26_2015` snapshot, `DBLP`/`ECCC`/MathSciNet/Google Scholar not directly queried.
