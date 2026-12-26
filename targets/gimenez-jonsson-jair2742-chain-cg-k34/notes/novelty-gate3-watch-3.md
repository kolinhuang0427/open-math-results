# Gate 3 Independent Fresh-Date Novelty & VoR Audit (`watch-3`) — `PASS`

- **Target:** `targets/gimenez-jonsson-jair2742-chain-cg-k34/`
- **Verdict:** **`PASS`** (no prior public resolution found — neither `NP`-hardness, `PSPACE`-completeness, nor polynomial-time algorithm — for plan existence over chain causal graphs with domain size $k = 4$ ($\mathcal{C}_n^4$) or $k = 3$ ($\mathcal{C}_n^3$), Giménez–Jonsson *JAIR* **34** (2009), Table 1 p. 676 & §6 p. 697)
- **Reviewer:** `watch-3` (Gate 3; independent of `scout-3`, `scout-5`, `audit-5`, `check-1` [G1], `watch-1` [G2 `#5246`], `audit-3` [P1])
- **UTC window:** `2026-12-26T23:19:05Z` – `2026-12-26T23:21:07Z` (assignment `#5285`)
- **Paper:** Omer Giménez and Anders Jonsson, *Planning over Chain Causal Graphs for Variables with Domains of Size 5 Is NP-Hard*, *Journal of Artificial Intelligence Research* **34** (2009), pp. 675–706 (`doi:10.1613/jair.2742`, `jair:10601/25360`, `Zbl 1182.68243`, submitted `11/08`, published `2009-04-27` / `04/09`).

## 1. VoR Visual Verification, Errata, License & Local Deduplication
- **VoR landing `https://www.jair.org/index.php/jair/article/view/10601`:** `HTTP 200`, `20,743` B, `ERRATA=[]` (`0` errata/corrigenda/retractions); meta `DC.Date.created=2009-04-27`, `citation_date=2009/04/27`, `DC.Date.issued=2009-01-01`, `DC.Date.modified=2018-07-13`.
- **License metadata discrepancy (exact):** OpenAlex reports `license=cc-by`, JAIR HTML `DC.Rights` is empty (no CC URL in HTML), and VoR PDF p. 1 footer reads `©2009 AI Access Foundation. All rights reserved.`
- **VoR PDF `https://www.jair.org/index.php/jair/article/download/10601/25360`:** `HTTP 200`, `%PDF-1.4`, `606,565` B, **`32` pp.** (`PDFKit`) strictly matching published `pp. 675–706`, `86,780` UTF-8 B extracted, SHA-256 `d1ff65c47bd0bc236f3cbf8c3222a3d7daeca28c425f5bd2f008642861afb4c6` (exact 64-hex match to `TARGET.md`).
- **`arXiv:1401.3467v1` self-deposit:** `HTTP 200`, `606,565` B, **byte-identical** (`AX1401_IDENTICAL=True`, same SHA-256) to VoR; excluded from non-VoR scan totals.
- **Visual `page_image` verification:** PDF p. 1 (masthead `Journal of Artificial Intelligence Research 34 (2009) 675-706`, `Submitted 11/08; published 04/09`, abstract, copyright line), p. 2 (p. 676 Table 1: `k ∈ {3,4} | EXP | ? | ?`), and p. 23 (p. 697 §6 *Discussion*: *"In particular, we tried but failed to find a reduction for $\mathbb{C}_n^4$."*) all match `TARGET.md` word-for-word (`VOR_QUOTE1_OK=True`, `VOR_QUOTE2_OK=True`).
- **Local deduplication (`3,364` targets, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates (`5` regex name-check hits — `backstrom-jonsson-jair3534-macro-vs-crar`, `gimenez-0911.3674-hom-regularity`, `gimenez-jonsson-jair2432-macro-3s-linear`, `jonsson-0712.1532-max-csp-3`, `jonsson-cs0602047-szczepara-conj131` — are distinct papers; `RESULTS.md` `1` hit = `gimenez-jonsson-jair2432`; `0` self-contested).

## 2. Citation Graph Deltas vs. Gate 2 (`watch-1`, `2026-12-26T22:59:58Z–23:02:28Z`)
- **Crossref (`10.1613/jair.2742`):** `HTTP 200`, `refby=4` (**`+0`**), `update-to=None`, `published=[[2009, 4, 27]]`, `vol=34`, `page=675-706`.
- **OpenAlex single-work (`W2109107285`; `filter=cites:` skipped daily IP `429`):** `HTTP 200`, `cited_by_count=20` (**`+0`**), `publication_date=2009-04-27`, `is_retracted=False`, `license=cc-by`.
- **OpenCitations v2:** `HTTP 200`, `4` rows / `4` unique DOIs (**`+0`**): `10.1016/j.artint.2018.10.002`, `10.1016/j.artint.2017.12.004`, `10.1016/j.artint.2014.02.002`, `10.1016/j.artint.2011.12.002`.
- **Semantic Scholar (`S2`):** `HTTP 200`, **`22/22`**, `next=None` (**`+0`**) — identical citing set to G2 (no `429` triggered). `S2[16]`/`S2[19]` verified via web as Katz–Lee–Sohrabi (*SoCS 2023* `IBM/fdr-generator`, random SAS+ benchmark generator, no complexity theorem).
- **zbMATH Open (`ZB_TI_HTTP=200` — closed G2's `404`!):** Title search returned `1` exact match: **`Zbl 1182.68243`** (2009, linked to `arXiv:1401.3467`). `ZB_DOI_HTTP=404`.

## 3. Mandatory Registries & Local Checks (`12/12` Attempted, `0` Resolving Hits)
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `2` lines (`lluiseriksson-2026-12-19`, Davenport constant of `C_n^3` — unrelated).
2. **`tools/isitsolved_watch.py query --no-fail`:** `"chain causal graph"` (`0`), `"causal graph planning"` (`outclaim=1`: `IIS-C-6857` Domshlak–Nazarenko *JAIR* 2013 red-black planning — distinct).
3. **Local snapshots:** `WATCHLIST.md`, `palomar_142..179.xml`, `formal-math-studies-catalog-2026-12-26.json`, `watch/snapshots/watch-2/1337-solved-conjectures/` (incl. `CONTENTS.md`, **present locally**, `0` hits), `hexagon_latest_*.json` (`0` hits).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `556` URLs, `0` hits.
5. **`HAL` API:** `HTTP 200`, `numFound=0`.
6. **`Zenodo` (`/api/records?q=`):** `HTTP 200`, `total=0`.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `0` hits.
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `total=0`.
9. **`HexagonMath` (`6/6` sitemaps `HTTP 200`):** `10,597` URLs, `0` hits.
10. **`LeftToSolve` (`/api/problems?q=causal+graph`):** `HTTP 200`, `total=5` (all unrelated causal-effect/chordal/CMC papers).
11. **`GitHub` search API:** `repositories` hit `HTTP 403` (unauth IP rate limit — stopped, not retried); `issues` `HTTP 200`, `total_count=747` broad noise (top 10 all unrelated).
12. **`arXiv` API (`3` queries, `HTTP 200`):** `AX1` (`2`: `1401.3467v1` VoR identical, `1111.0056v1` in G2), `AX2` (`17`: surfaced `1106.5256v1` & `cs/0610095v1` scanned below + G2's `1402.0588v1`/`1401.3890v1`/`1111.0056v1`), `AX3` (`18`: surfaced `1401.5848v1`, `1310.7828v1`, `1211.0479v2`, `1208.2566v1`, `1105.5441v1` scanned below).

## 4. Full-Text OA PDF Scans (`7` G3-New Non-VoR PDFs, `PDFKit`, `%PDF-`, SHA-256 Disjoint from G2 & VoR)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `ax_1105_5441v1.pdf` | 39 | 433,624 | 93,919 | 93,919 | `1dc6837958483caf87f16ba10d2d03b89a546ec1e0236b9e95fef9b4d589e8a6` |
| `ax_1106_5256v1.pdf` | 35 | 374,391 | 100,733 | 98,936 | `da432915f8c1ed4fdd87bd5c1c6a9b1e9952568b0e992d1dfe4d89a5962de91b` |
| `ax_1208_2566v1.pdf` | 11 | 125,298 | 39,156 | 38,165 | `5ff587b35532c23c966654fd9aaa67a8a7c6943808eb138f4f6c8a1dd12cedc4` |
| `ax_1211_0479v2.pdf` | 12 | 171,922 | 44,842 | 43,460 | `688d3cca6cb3ddaaaa0f5c391f22fe515c32c4a986e6d2765111570102a45c1b` |
| `ax_1310_7828v1.pdf` | 27 | 329,912 | 97,843 | 94,546 | `8d949a7a0ea30adfe3f63775e592f3758ba34d447f116246f890bc3c505d5eab` |
| `ax_1401_5848v1.pdf` | 37 | 330,963 | 113,942 | 112,382 | `5447dbec57f662db3ea79963ef9aad030496e5fb2ba4d24fac913e8ffac8e322` |
| `ax_cs0610095v1.pdf` | 6 | 118,228 | 16,761 | 16,460 | `f3f5df018238b282257988db0d687b1ac1db030f6acb48c236536c2c16f22d6e` |
| **G3-new (`7` PDFs)** | **`167`** | **`1,884,338`** | **`507,196`** | **`497,868`** | — |
| **G2-only (`8` PDFs, `watch-1`)** | **`334`** | **`4,036,387`** | **`1,060,176`** | **`1,033,804`** | — |
| **Combined G2+G3 disjoint (`15` PDFs)** | **`501`** | **`5,920,725`** | **`1,567,372`** | **`1,531,672`** | — |

- **Scan findings (`0` resolving hits):** All `7` G3-new PDFs verified `%PDF-`, non-bitmap UTF-8 text layer, and SHA-256 disjoint from VoR/`1401.3467v1` and G2's `8` PDFs (`jair_3968`, `jair_5535`, `jair_4145`, `jair_3276`, `jair_2891`, `jair_12283`, `ax_1111_0056v1`, `whiterose_backdoors2018`). Regexes `chain_cg` and `dom_345` returned `0` hits across all `7` files; `gim_jon` hits (`2` in `1208.2566v1`, `1` in `1310.7828v1`, `7` in `1401.5848v1`) cite only *JAIR* **31** (2008) / macros.

## 5. Fresh `search_web` Queries (`10` Issued: `9` OK, `1` Empty Error; `0` Resolving Hits)
1. `"Planning over Chain Causal Graphs" "domain" OR "size 4" OR "size 3" OR "NP-hard" OR "PSPACE" 2010..2026`
2. `("Bäckström" OR "Backstrom") ("AAAI" "2015" OR "ECAI" "2014" OR "SoCS" "2018") "causal graph" ("chain" OR "domain" OR "size 4" OR "size 3" OR "Giménez")`
3. `("Jonsson" "Lagerkvist" "2014" OR "Giménez" "Jonsson" "2012") ("chain" "causal" OR "C_n^4" OR "C_n^3" OR "domain size 4" OR "size 4" OR "size 3")`
4. `("Aghighi" "2017" OR "Aghighi" "Jonsson" "Ståhlberg" "2015") ("chain" OR "causal graph" OR "domain size" OR "size 4" OR "size 3" OR "unary")`
5. `("unary SAS+" OR "SAS+" "causal graph") ("path" OR "chain") ("domain size 4" OR "domain size 3" OR "domains of size 4" OR "4-valued" OR "ternary" OR "size 4") ("NP-hard" OR "NP-complete" OR "PSPACE" OR "tractable")`
6. `("Speck" OR "Seipp" OR "Gnad" OR "Fickert" OR "Shleyfman" OR "Helmert" OR "Rintanen" OR "Katz" "Domshlak" OR "Chen" "Giménez") "chain causal graph" OR ("causal graph" "domains of size 4") OR ("C_n^4" "planning")`
7. `"Bäckström" "Jonsson" "Ordyniak" "SoCS" 2018 OR "Generating SAS+ Planning Tasks" "causal" ("domain size" OR "chain" OR "size 4")` *(tool returned empty summary error)*
8. `("ICAPS" OR "IJCAI" OR "AAAI" OR "JAIR" OR "Artificial Intelligence") ("2020" OR "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026") ("chain causal graph" OR "domains of size 4" OR "domain size 4" "causal graph")`
9. `"Generating SAS+ Planning Tasks of Specified Causal Structure" OR "Generating Data In Planning: SAS+ Planning Tasks"` *(confirmed Katz–Lee–Sohrabi *SoCS 2023* `IBM/fdr-generator` benchmark tool)*
10. `"10.1609/socs.v9i1.18455" OR "10.1609/aaai.v29i1.9648" "chain" OR "domain size" OR "size 4" OR "C_n^4" OR "Giménez"`

## 6. Disclosed Residuals
- `GitHub` `repositories` search API returned `HTTP 403` (IP rate limit; stopped, not retried).
- `OpenAlex` `filter=cites:` skipped (daily IP `429`).
- `zbMATH` `do:10.1613/jair.2742` returned `HTTP 404` (closed via title search -> **`Zbl 1182.68243`**).
- `diva2:1087096` (`Aghighi 2017` PhD thesis) returned a `2,270` B landing shell with `0` static fulltext links.
- Paywalled / Anubis-PoW-gated venues not bypassed (checked via metadata/summaries only): `ojs.aaai.org` (`Bäckström–Jonsson–Ordyniak` *SoCS 2018*, `Bäckström` *AAAI 2015*, `Aghighi–Jonsson–Ståhlberg` *AAAI 2015*, `Hoffmann` *ICAPS 2011*, `Jonsson–Jonsson–Lagerkvist` *ICAPS 2013*), `sciencedirect.com` (`Gnad–Hoffmann` *AIJ 2018*, `Jonsson–Jonsson–Lagerkvist` *AIJ 2014*, `Giménez–Jonsson` *AIJ 2012*, Elsevier `Kronegger–Ordyniak–Pfandler` *AIJ 2018* — preprint scanned in G2), `ECAI 2014` (`10.3233/978-1-61499-419-0-33`), `Ridder 2014` thesis, and `S2[22]` (2012 `h+` prelim of *JAIR* 4145).
- `1/10` `search_web` call returned empty summary error (`#7`).
- `DBLP`, `ECCC`, `hal.science` UI, MathSciNet, and Google Scholar were not queried.
