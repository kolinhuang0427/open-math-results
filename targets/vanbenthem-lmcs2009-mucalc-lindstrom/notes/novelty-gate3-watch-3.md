# Gate 3 Independent Fresh-Date Novelty & VoR Audit (`watch-3`) — `PASS`

- **Target:** `targets/vanbenthem-lmcs2009-mucalc-lindstrom/`
- **Verdict:** **`PASS`** (no prior public proof, disproof, counterexample logic, or equivalent $\Phi_S^\theta$ construction found for Question 4.1 of van Benthem–ten Cate–Väänänen, *LMCS* **5**(3:3), 2009, §4.3 p. 25: *"Can the modal $\mu$-calculus be characterized in terms of bisimulation invariance and the finite model property?"*)
- **Reviewer:** `watch-3` (Gate 3; independent of `scout-1`, `scout-5`, `audit-3`, `check-1` [G1], `watch-4` [G2 `#99`], `audit-2` [P1/P2 #1], `audit-6` [P1 #2])
- **UTC window:** `2026-12-27T00:42:36Z` – `2026-12-27T00:44:42Z` (assignment `#5454`)
- **Paper:** Johan van Benthem, Balder ten Cate, and Jouko Väänänen, *Lindström Theorems for Fragments of First-Order Logic*, *Logical Methods in Computer Science* **5**(3:3), 2009, pp. 1–27 (`doi:10.2168/LMCS-5(3:3)2009`, `lmcs:895`, `arXiv:0905.3668v2`, `Zbl 1168.03017`; submitted Feb. 16, 2008; published Aug. 3, 2009).

## 1. VoR Visual Verification, `arXiv:0905.3668`, License, Errata & Local Deduplication
- **VoR landing `https://lmcs.episciences.org/895`:** `HTTP 200`, `66,845` B, `ERRATA=[]` (`0` errata/corrigenda/retractions), `citation_publication_date=2009-08-03`, `DC.date=2009-08-03`.
- **VoR PDF `https://lmcs.episciences.org/895/pdf`:** `HTTP 200`, `%PDF-`, `404,361` B, **`27` pp.** (`PDFKit`) strictly matching published `pp. 1–27`, `88,904` UTF-8 B extracted, SHA-256 `b187231189095046ceba3f07a1d83d24833fd90e1ff60fc2c2e96a0eefaaf943` (exact 64-hex match to `TARGET.md`).
- **License metadata (exact):** PDF p. 1 shows `CC Creative Commons` logo; PDF p. 27 footer reads *Creative Commons Attribution-NoDerivs License* linking `http://creativecommons.org/licenses/by-nd/2.0/`; landing page & Crossref record `https://arxiv.org/licenses/nonexclusive-distrib/1.0`; OpenAlex reports `license=None`.
- **`arXiv:0905.3668` version check:** `export.arxiv.org/api/query?id_list=0905.3668` confirms latest is **`0905.3668v2`** (`published: 2009-05-22T12:10:07Z`, `updated: 2009-08-04T09:39:35Z`, **no `v3+`**). `ax_0905_3668v2.pdf` (`404,361` B) is **byte-identical** to `vor.pdf` (`AXV2_IDENTICAL=True`; excluded from non-VoR totals). `ax_0905_3668v1.pdf` (`27` pp., `397,032` B, distinct SHA-256) is tracked separately in §4 with totals reported **both including and excluding `v1`**.
- **Visual `page_image` check:** PDF pp. 1 (masthead `Vol. 5 (3:3) 2009, pp. 1–27`, `Submitted Feb. 16, 2008`, `Published Aug. 3, 2009`), 11 (§3.1 abstract modal logic axioms & fn. 2), 25 (§4.3 **Question 4.1** & fn. 5), and 27 (CC BY-ND 2.0 footer) all match `TARGET.md` word-for-word.
- **Local deduplication (`3,388` targets, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates, `0` self-contested, `0` `RESULTS.md` hits.

## 2. Citation Graph Deltas vs. Gate 2 (`watch-4`, `2026-12-27T00:17:21Z–00:20:18Z`)
- **Crossref (`10.2168/LMCS-5(3:3)2009`):** `HTTP 200`, `is-referenced-by-count=13` (**`+0`**), `update-to=None`, `published=[[2009, 8, 3]]`.
- **OpenAlex single-work (`W2114875992`; `filter=cites:` skipped daily IP `429`):** `HTTP 200`, `cited_by_count=30` (**`+0`**), `publication_date=2009-08-03`, `is_retracted=False`, `license=None`.
- **OpenCitations v2:** `HTTP 200`, `12` rows / `12` unique DOIs (**`+0`**).
- **zbMATH Open (`HTTP 200`):** **`Zbl 1168.03017`**, `errata=None`.
- **Semantic Scholar (`S2`, `HTTP 200`):** **`39/39`**, `next=None` (**`+0`**; identical citing set to G2, no `429` triggered).

## 3. Mandatory Registries & Local Checks (`12/12` All `HTTP 200`, `0` Collisions)
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `0` lines across `0/873` files.
2. **`tools/isitsolved_watch.py query --no-fail`:** `"mu-calculus Lindstrom"` (`0`), `"bisimulation finite model property"` (`0`).
3. **Local snapshots (`36` checked):** `WATCHLIST.md`, `palomar_18*.xml`, `formal-math-studies-catalog-2026-12-26.json`, `1337-solved-conjectures/` (incl. `CONTENTS.md`), `hexagon_latest_2026-12-26*.json`: `0` hits.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `558` URLs, `0` hits.
5. **`HAL` API:** `HTTP 200`, `numFound=0`.
6. **`Zenodo` (`/api/records?q=` — closed G2 timeout!):** `HTTP 200`, `total=0`.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `0` hits.
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `total=0`.
9. **`HexagonMath` (`6/6` sitemaps `HTTP 200`):** `10,678` URLs, `0` hits.
10. **`LeftToSolve` (`/api/problems?q=mu-calculus`):** `HTTP 200`, `238` items, `0` relevant hits (`lindstr|bisim|benthem|vaananen|finite model`).
11. **`GitHub` search API:** `repositories` `HTTP 200` (`total_count=0`); `issues` `HTTP 200` (`total_count=5`: 5 unrelated `atlas-lean` PRs).
12. **`arXiv` API (`HTTP 200`):** `AX1` (`8`, incl. `2608.08755v2` Aug 2026), `AX2` (`18`, incl. `2610.15475v1` Oct 2026, `2601.19641v1` Jan 2026, `2407.12677v7` Nov 2026, and 7 more scanned below).

## 4. Full-Text OA PDF Scans (`12` G3-New Non-VoR PDFs, `PDFKit`, `%PDF-`, 64-hex SHA-256 Disjoint from VoR/`v2` & G2's `14`)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `ax_0905_3668v1.pdf` *(preprint v1)* | 27 | 397,032 | 88,749 | 86,410 | `57f86857bb447a06a6eaae089a2bc15ae8cb6d845d4ec186e023731a083158b1` |
| `ax_1401_4374v2.pdf` | 57 | 551,750 | 144,143 | 135,778 | `175cedb77553326d20244e492cc730503c7e0c834cbce9dd9d6d46552be592a2` |
| `ax_1501_02607v2.pdf` | 70 | 845,032 | 195,470 | 186,221 | `40f26af47113ed67205b7c9b6c289f0e62f9c3ece8d2436688fda39077f31ec2` |
| `ax_1501_07215v1.pdf` | 35 | 386,079 | 86,030 | 81,814 | `4ec7a1d10ce15f6ced4236393e49b694f6a7cce885d1a06717751dfc048d4c43` |
| `ax_1704_08637v2.pdf` | 50 | 641,981 | 156,103 | 149,363 | `a81ea68faedcdbc0de00efdd550fdfa57ddc9ba966f80bdf0457c3aa488c2455` |
| `ax_1710_04628v1.pdf` | 29 | 567,983 | 91,575 | 85,272 | `33416012bcdf5d142641fedba1ee58a107ed94997e0853b1296f29da13f9c76f` |
| `ax_1710_10706v7.pdf` | 38 | 616,727 | 122,078 | 115,966 | `cfb44250678f306b0ab15b52efca5fdb7016758c555b680b896d2f036179ff46` |
| `ax_1905_06668v1.pdf` | 21 | 608,556 | 55,476 | 53,604 | `129f17d7236caa64f65740eb8a711ce3715cfc6a8b9a9299512c6d3ac716045d` |
| `ax_2407_12677v7.pdf` | 56 | 1,176,968 | 168,989 | 165,958 | `84875a0b6e1226e4a8602a7af36825bc8d0a69d738157f87a6727758db96f9e5` |
| `ax_2601_19641v1.pdf` | 16 | 531,838 | 70,713 | 67,774 | `13b607334b3b0c61798979e0bff5d5978e23534e9919fc5ff6ed67665453059d` |
| `ax_2608_08755v2.pdf` | 14 | 420,689 | 32,515 | 31,041 | `4c10c2aa9ffa3cc98b0f4fa296182843d9e84675152f010694242c016334dba7` |
| `ax_2610_15475v1.pdf` | 18 | 269,677 | 58,363 | 55,583 | `0573d92a29b4d9415190f115904414a7098c94b96ea9478874f356200d2e5d89` |
| **G3-new excl. `v1` (`11` PDFs)** | **`404`** | **`6,617,280`** | **`1,181,455`** | **`1,128,374`** | — |
| **G3-new incl. `v1` (`12` PDFs)** | **`431`** | **`7,014,312`** | **`1,270,204`** | **`1,214,784`** | — |
| **G2-only (`14` PDFs, `watch-4`)** | **`580`** | **`6,797,266`** | **`1,415,285`** | **`1,337,963`** | — |
| **Combined G2+G3 disjoint excl. `v1` (`25` PDFs)** | **`984`** | **`13,414,546`** | **`2,596,740`** | **`2,466,337`** | — |
| **Combined G2+G3 disjoint incl. `v1` (`26` PDFs)** | **`1,011`** | **`13,811,578`** | **`2,685,489`** | **`2,552,747`** | — |

- **Scan findings (`0` resolving hits):** All `11` independent G3-new PDFs (`ax_1401_4374v2` Carreiro–Facchini–Venema, `ax_1501_02607v2` Carreiro, `ax_1501_07215v1` & `ax_1704_08637v2` Enqvist–Seifan–Venema, `ax_1710_04628v1` Enqvist, `ax_1710_10706v7` Venema et al. Aug 2022, `ax_1905_06668v1` Blumensath–Wolf, `ax_2407_12677v7` Colcombet–Doumane–Kuperberg Nov 18, 2026 [finite-graph Janin–Walukiewicz, distinct from Q4.1], `ax_2601_19641v1` Bruse–Lange Jan 2026, `ax_2608_08755v2` Das Aug 2026, `ax_2610_15475v1` Bruse–Kronenberger–Lange Oct 2026) returned **`0` hits** on `q41`, `lind_mu`, `bisim_fmp`, and `powers2`. `ax_0905_3668v1.pdf` repeats Question 4.1 verbatim. Every PDF verified `%PDF-`, non-bitmap UTF-8 text layer, pairwise unique 64-hex lowercase SHA-256, and disjoint from VoR/`v2` and all `14` G2 PDFs.

## 5. Fresh `search_web` Queries (`8` Total, `0` Resolving Hits)
1. `"Lindström theorem" ("mu-calculus" OR "μ-calculus" OR "PDL" OR "CTL") ("bisimulation" "finite model property" OR "FMP" OR "counterexample" OR "characterization")`
2. `("Enqvist" "2013" OR "Enqvist" "2016" OR "Enqvist" "Venema" OR "Sturm" "Venema" OR "Fontaine") ("Lindström" OR "Lindstrom") ("mu-calculus" OR "μ-calculus" OR "fixpoint" OR "bisimulation invariance")`
3. `("van Benthem" "ten Cate" "Väänänen" "2009" OR "0905.3668" OR "LMCS-5(3:3)2009") ("Question 4.1" OR "4.1" OR "mu-calculus" OR "μ-calculus" OR "finite model property")`
4. `("de Rijke" "1995" OR "Otto" "2004" OR "Otto" "2012" OR "Dawar" "Otto" OR "Janin" "Walukiewicz") ("Lindström" OR "Lindstrom") ("mu-calculus" OR "μ-calculus" OR "finite model property" OR "FMP" OR "bisimulation")`
5. `("2407.12677" OR "Colcombet" "Doumane" "Kuperberg") ("Lindström" OR "Lindstrom" OR "finite model property" OR "FMP" OR "Question 4.1" OR "van Benthem")`
6. `("Bradfield" OR "Walukiewicz" OR "Grädel" OR "Gradel" OR "Sano" OR "Ma" OR "Badia" OR "Liao" OR "Pinheiro Fernandes") ("mu-calculus" OR "μ-calculus") ("Lindström" OR "Lindstrom" OR "abstract modal logic")`
7. `("abstract modal logic" OR "abstract local logic") ("mu-calculus" OR "μ-calculus") ("bisimulation" OR "finite model property" OR "FMP" OR "powers of two" OR "deadlock")`
8. `("Zoghifard" "Pourmahdian" OR "Jobczyk" OR "Džamonja" "Väänänen" OR "Makowsky" "Zamansky") ("mu-calculus" OR "μ-calculus" OR "Question 4.1" OR "LMCS" "2009")`

## 6. Disclosed Residuals
- `OpenAlex` `filter=cites:` skipped (daily IP `429`); `S2 ARXIV:0905.3668` not retried after G2 `429` (`S2 DOI` succeeded `39/39`).
- Closed / paywalled citers (same set as G2, checked via metadata/summaries only, not bypassed): `Enqvist 2013` (`10.1007/s11787-013-0078-9`), `Enqvist 2016` (*JLC* coalgebraic Lindström), `Liao 2022/2023` (`10.1007/s11787-022-00316-6`), `Pinheiro Fernandes 2025` (`10.1007/s11225-025-10172-2`), `Badia 2016`, `Väänänen 2012`, `Grädel–Otto 2014`, `Jobczyk 2025`, `van Benthem 2010`, `van Benthem–Bezhanishvili 2019/2020`, `van Benthem–Liu 2020`, `Makowsky–Zamansky 2017`, `Sano–Ma 2010`, `Ma 2010`, `Otto–Piro 2008`.
- `DBLP`, `ECCC`, `hal.science` UI, MathSciNet, and Google Scholar were not queried.
