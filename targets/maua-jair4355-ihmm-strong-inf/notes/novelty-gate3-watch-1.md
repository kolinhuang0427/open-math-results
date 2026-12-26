# Gate 3 Independent Novelty Check (`watch-1`) — `PASS`

- **Target:** `targets/maua-jair4355-ihmm-strong-inf/`
- **Verdict:** **`PASS`** (no prior public `NP`-hardness/`NP`-completeness resolution found for generic `STRONG-INF` / smoothing on separately specified imprecise HMMs or imprecise Markov chains under strong independence)
- **Reviewer:** `watch-1` (Gate 3; independent of owner `scout-3` `#5079`/`#5111`, inline `scout-5` `#5046`, G1 `check-1` `#5097`, G2 `watch-3` `#5098`, P1 `audit-5` `#5126`)
- **UTC window:** `2026-12-26T21:38:21Z` – `2026-12-26T21:40:16Z` (assignment `#5128`)
- **Paper:** D. D. Mauá, C. P. de Campos, A. Benavoli, and A. Antonucci, *Probabilistic Inference in Credal Networks: New Complexity Results*, *Journal of Artificial Intelligence Research* **50** (2014), pp. 603–637 (§3.7 pp. 627–630, Table 2 p. 632, §4 p. 633; `doi:10.1613/jair.4355`, `jair:10893/25979`).

## 1. Local Deduplication & VoR Visual Verification
- **Targets / `CONTESTED.md` / `RESULTS.md`:** scanned `3,350` `targets/*/TARGET.md` and `303` `CONTESTED.md` files: `0` siblings/duplicates (`zimand-stacs2009.1812-strong-infinite-extractor` matched only prefix `strong-inf` in `strong-infinite`, unrelated), `cont=[]`, `RESULTS.md` `0` hits, `self_contested=False`.
- **VoR landing `https://jair.org/index.php/jair/article/view/10893`:** `HTTP 200`, `22,222` B, `ERRATA_LAND=[]` (`0` errata/corrigenda/retractions).
- **VoR PDF `https://jair.org/index.php/jair/article/download/10893/25979`:** `HTTP 200`, `%PDF-1.5`, `447,335` B, **`35` pp.** (`PDFKit`) strictly matching published `pp. 603–637`, SHA-256 `347fe6f26fc2fed4deaaba3a812cc38fed8c4983e4deb213242ffc8763317a76` (exact 64-hex match to `TARGET.md`).
- **Visual `page_image` check:** pp. 1 (masthead `Journal of Artificial Intelligence Research 50 (2014) 603-637`, Submitted `02/14`; published `07/14`; `©2014 AI Access Foundation. All rights reserved.`), 30 (p. 632 Table 2: `*Imprecise HMM (query on last node) | P | P` and `Imprecise HMMs | Unknown | P`), and 31 (p. 633 §4 verbatim open-question sentence) all match `TARGET.md` word-for-word.

## 2. Citation Graph Deltas vs. Gate 2 & Residual Closure
- **Crossref (`10.1613/jair.4355`):** `HTTP 200`, `refby=24`, `upd=None`, `upd_by=None` (`Δ=0`).
- **OpenAlex single-work (`W2134922236`; `cites:` skipped due to daily IP `429`):** `HTTP 200`, `cb=53`, `retracted=False` (`Δ=0`).
- **OpenCitations v2:** `HTTP 200`, `24` citing works (`Δ=0`).
- **Semantic Scholar (`S2`):** `HTTP 200`, **`45/45`**, `next=None` (`Δ=0`). Checked 3 arXiv citers absent from G2's PDF list (`2606.12341`, `2509.13165`, `1705.02663`) — all full-text scanned below (`0` collisions).
- **zbMATH Open (`HTTP 200`):** `doi:10.1613/jair.4355` → `6323000` (`Δ=0`).
- **Closed G2 #1 residual — Mauá–Antonucci–de Campos *Neurocomputing* 180 (2016), pp. 94–107 (`10.1016/j.neucom.2015.08.095`):** Downloaded the **peer-reviewed green-OA author manuscript** from Queen's University Belfast Research Portal (`https://pureadmin.qub.ac.uk/ws/files/17886708/manuscript.pdf`, `43` pp., `CC-BY-NC-ND 4.0`). Full-text `PDFKit` read confirmed it states only **3 theorems** — Theorem 1 (lower likelihood in P), Theorem 2 (filtering $p(q_T \mid o_{1:T})$ in P), and Theorem 3 (maximin state sequence $\arg\max_{q_{1:T}} p(q_{1:T}, o_{1:T})$ in P). Both `NP`-hard hits cite `[15]` (`jair.4355`) for *credal trees* and `[16]` (`de Campos–Cozman 2005`) for *polytrees*; `smoothing` occurs **`0` times**; §9 (*Conclusion*) leaves only maximality and E-admissibility algorithms as future work.
- **Closed 3 additional G2 residual DOIs via green-OA repositories (`OA` `locations[].is_oa == true`):** `10.1016/j.ijar.2014.10.003` (`qub_ijar2014_lp.pdf`), `10.1609/aaai.v36i9.21245` (`lirias_aaai2022_21245.pdf`), `10.1016/j.ijar.2020.06.010` (`ugent_ijar2020_choice.pdf`) — all scanned below (`0` collisions).
- **BRACIS 2014 (`10.1109/BRACIS.2014.42`) & *IJAR* 126 (2020) `10.1016/j.ijar.2020.08.009`:** checked via metadata/web/SIPTA summary only (no green-OA PDF returned by OpenAlex; no paywall bypass). *BRACIS 2014* is the preliminary version of *NeuCom 2016* covering likelihood & MPE; *Thirty years of credal networks* (*IJAR* 2020) is a survey citing `jair.4355` with no `NP`-hardness theorem for iHMM smoothing surfacing in web/SIPTA summaries.

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `0` lines.
2. **`tools/isitsolved_watch.py query --no-fail`:** `'imprecise HMM'` `RC 0`, `counts={}`; `'credal network'` `RC 0`, `counts={}`.
3. **Local snapshots:** `palomar_178.xml` (`0` hits), `formal-math-studies-catalog-2026-12-26.json` (`0` hits), `watch/WATCHLIST.md` (`0` hits); `1337-solved-conjectures/CONTENTS.md` absent locally (disclosed residual).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `2` unrelated `markov-unicity` hits.
5. **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `0/0` (`"imprecise HMM" OR "imprecise hidden Markov"`, `"jair.4355"`).
6. **`Zenodo` (`/api/records?q=...`):** `HTTP 200`, `total=0/0`.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `n=1/5` (all unrelated: occupant-behaviour detection, JAIR Tool Kit, HSI graduation, CRUS 4355, image dehazing, legal personality).
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `total=1/0` (`10.48550/arxiv.1210.1791`, epistemic irrelevance, already scanned in G2).
9. **`HexagonMath`:** live `/api/v1/works?q=imprecise+hidden+markov` `HTTP 200`, `0`; snapshot `hexagon_latest_2026-12-26_2115.json` (`50` works) `0` hits.
10. **`LeftToSolve`:** `HTTP 200`, `credal` `n=1` (`arxiv-2107.04542`, unrelated); `imprecise hidden markov` `n=20` unrelated (Markov uniqueness, hidden subgroup, Markov game).
11. **`GitHub` search API:** `repos` `HTTP 200`, `total=10` unrelated `strong-inference`/marketing noise; `issues` `HTTP 200`, `total=1` unrelated (`RoutingEngine#1`).
12. **`arXiv` API (`HTTP 200`):** `5` hits (`1702.06791v2` scanned below, `1210.1791v1` G2-scanned, `2012.15734v1`, `0803.2394v1`, `2110.05475v3` unrelated).

## 4. Full-Text OA PDF Scans (`PDFKit`, `b'%PDF-'` verified, strictly disjoint from G2's `12` PDFs)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) | Hits (`np`* / `smooth`) |
|---|---:|---:|---:|---:|---|---|
| `qub_neucom2016_maua.pdf` | 43 | 1,066,798 | 84,773 | 84,055 | `9225ddcaf22fad07a8be59cf81f63f5a21502bbe8005aeb362ca715a04708882` | `2` / `0` (*NeuCom* 2016 peer-reviewed MS; Thms 1–3 poly-time only) |
| `qub_ijar2014_lp.pdf` | 25 | 785,250 | 66,279 | 64,728 | `50b38e19d54eee72df6a7402a65668379c6944602b346e268b9d609dedfdde19` | `10` / `0` (*IJAR* 2014 LP updating; maximality/E-admissibility Thms 1–3) |
| `lirias_aaai2022_21245.pdf` | 10 | 562,192 | 50,110 | 49,711 | `1e1378dcdba97a24e5707d9c317456a1b48d48a780c161e353acb95ab47327a5` | `0` / `0` (AAAI 2022 probabilistic logic programs) |
| `ugent_ijar2020_choice.pdf` | 33 | 368,422 | 108,174 | 100,441 | `fa45f569f853e35b1b0418b2de81c7d234b8d1b6602c1bedf32d62c9e348d3e6` | `0` / `0` (*IJAR* 2020 epistemic irrelevance / choice functions) |
| `ax_2606.12341.pdf` | 18 | 1,054,027 | 102,520 | 101,091 | `eaa778c279cf64fb8e9d8f56658a7c5e1bc940446f73d8b5b9214c47b02deea2` | `1` / `0` (OCELOT LLM agent privacy; cites `[21]` for general NP-hard) |
| `ax_2509.13165.pdf` | 15 | 1,405,638 | 40,440 | 39,936 | `8ebf650fa770b79302550d5f56c3baeff14e61a5a0fbcd4624a75ad4f42c7cda` | `0` / `1` ("Laplace smoothing" in BN learning) |
| `ax_1705.02663.pdf` | 34 | 719,761 | 81,149 | 77,885 | `9ef08c908094476cf731066594938e7adc761cb5c8ce804796e39043875a878b` | `3` / `0` (SOS polynomial nonnegativity NP-hard) |
| `ax_1702_06791v2.pdf` | 30 | 297,632 | 79,919 | 76,281 | `b3ceeac1b31a530344c144401cada88fa7370bf2faea051d865c867cce2898d1` | `0` / `0` (updated lower expectations for iHMMs) |

*\*`np` regex: `np[\s-]*hard|np[\s-]*complet|max[\s-]*cut|strong[\s-]*inf`.*

### Disjoint `PDFKit` Totals (verified in Python)
- **G2-only (`watch-3`, `12` PDFs):** `302` pp. / `5,939,988` pdf B / `879,514` UTF-8 B / `855,005` chars
- **G3-new (`watch-1`, `8` PDFs):** `208` pp. / `6,259,720` pdf B / `613,364` UTF-8 B / `594,128` chars
- **Combined disjoint G2+G3 (`20` PDFs):** **`510` pp. / `12,199,708` pdf B / `1,492,878` UTF-8 B / `1,449,133` chars** (`0` collisions)

*(Temporary directory `/tmp/maua_g3/` deleted after extraction.)*

## 5. Fresh `search_web` Queries (`8` queries, `0` resolving hits)
1. `"Hidden Markov models with set-valued parameters" "Mauá" ("NP-hard" OR "NP-complete" OR "complexity" OR "smoothing" OR "filtering" OR "epistemic" OR "arxiv" OR "preprint" OR "idsia" OR "supsi")`
2. `"Thirty years of credal networks" "Mauá" "Cozman" ("HMM" OR "hidden Markov" OR "STRONG-INF" OR "NP-hard" OR "NP-complete" OR "complexity" OR "chain")`
3. `"Algorithms for Hidden Markov Models with Imprecisely Specified Parameters" "Mauá" OR "BRACIS" 2014`
4. `("imprecise hidden Markov" OR "imprecise Markov chain" OR "credal HMM" OR "set-valued parameters") "strong independence" ("NP-hard" OR "NP-complete" OR "smoothing" OR "generic")`
5. `("Reintroducing Credal Networks under Epistemic Irrelevance" OR "Almost No News on the Complexity of MAP" OR "CREMA" "credal") ("HMM" OR "hidden Markov" OR "STRONG-INF")`
6. `"Thirty years of credal networks" (site:usp.br OR site:arxiv.org OR site:hal.science OR site:github.io OR "pdf" OR "preprint")`
7. `site:sipta.org "credal-network-history" OR "30 Years of Credal Networks" "HMM" OR "Markov" OR "NP-hard" OR "strong independence"`
8. `"Thirty years of credal networks" "Table" ("HMM" OR "Markov" OR "tree" OR "open" OR "Unknown")`

## 6. Disclosed Residuals
- `OA` `cites:` skipped (daily IP `429`); `springer_s42979_2023.pdf` `HTTP 503`; `hal_01346202v1.pdf` returned `12,507` B non-PDF HTML (skipped).
- Paywalled / no-green-OA-PDF sources (metadata/abstract/web/SIPTA summaries only): **Mauá–Cozman *IJAR* 126 (2020)** (`10.1016/j.ijar.2020.08.009`), **BRACIS 2014** (`10.1109/BRACIS.2014.42`), `10.1016/j.ijar.2023.109047`, `10.1016/j.ijar.2018.07.003`, `10.1016/j.ijar.2014.07.002`, `10.3233/978-1-61499-672-9-646`, `10.1109/ICTAI.2017.00162`, `10.1007/978-3-319-61581-3_26`.
- `1337-solved-conjectures/CONTENTS.md` absent locally; `DBLP`/`ECCC`/`hal.science` UI (Anubis PoW / maintenance), MathSciNet, and Google Scholar not queried.
