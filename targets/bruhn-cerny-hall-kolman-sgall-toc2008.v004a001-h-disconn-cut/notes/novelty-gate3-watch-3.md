# Gate 3 Independent Fresh-Date Novelty & VoR Audit (`watch-3`) — `PASS`

- **Target:** `targets/bruhn-cerny-hall-kolman-sgall-toc2008.v004a001-h-disconn-cut/`
- **Verdict:** **`PASS`** (no prior public unicriterion polynomial-time $2$-approximation or $O(1)$-approximation found for single-source uniform-capacity $h$-disconnecting cuts, Bruhn–Černý–Hall–Kolman–Sgall *ToC* **4**(1), 2008, §4 p. 16)
- **Reviewer:** `watch-3` (Gate 3; independent of `scout-2` [owner], `check-2` [G1 `#5197`], `watch-1` [G2 `#5201`], `audit-1` [P1])
- **UTC window:** `2026-12-26T22:41:19Z` – `2026-12-26T22:43:55Z` (assignment `#5221`)
- **Paper:** Henning Bruhn, Jakub Černý, Alexander Hall, Petr Kolman, and Jiří Sgall, *Single Source Multiroute Flows and Cuts on Uniform Capacity Networks*, *Theory of Computing* **4**(1), 2008, pp. 1–20 (`doi:10.4086/toc.2008.v004a001`, `toc:v004a001`, `CC BY-ND 2.0`, prelim. *SODA 2007*).

## 1. VoR Visual Verification, Errata & Local Deduplication
- **VoR landing `https://theoryofcomputing.org/articles/v004a001/`:** `HTTP 200`, `9,739` B, `ERRATA=[]` (`0` errata/corrigenda/retractions), license `creativecommons.org/licenses/by-nd/2.0/`.
- **VoR PDF `https://theoryofcomputing.org/articles/v004a001/v004a001.pdf`:** `HTTP 200`, `%PDF-1.4`, `307,782` B, **`20` pp.** (`PDFKit`) strictly matching published `pp. 1–20`, `55,865` UTF-8 B extracted, SHA-256 `3b4380cecfbebbd1ac8a177b5ab2b332eb56793114bbb9662ebae2c4d80f360a` (exact 64-hex match to `TARGET.md`).
- **Visual & verbatim check:** `vor_p1.png` masthead (*Theory of Computing*, Vol. 4 (2008), pp. 1–20, *SODA 2007* prelim) and `vor_p16.png` §4 *Open problems* match `TARGET.md`; verbatim opening sentence confirmed in extracted text (`QUOTE_OK: True`).
- **Local deduplication (`3,355` targets, `303` `CONTESTED.md`):** `0` siblings/duplicates (`bruhn-1402.4992-boxicity-treewidth` is distinct).

## 2. Citation Graph Deltas vs. Gate 2 (`watch-1`, `2026-12-26T22:21:08Z–22:23:49Z`)
- **Crossref (`10.4086/toc.2008.v004a001`):** `HTTP 200`, `is-referenced-by-count=5` (**`+0`**), `update-to=None`, `title=['']`.
- **OpenAlex single-work (`W1524698561`; `filter=cites:` skipped daily IP `429`):** `HTTP 200`, `cited_by_count=9` (**`+0`**), `is_retracted=False`, `publication_year=2007` (metadata quirk: OpenAlex records `doi: https://doi.org/10.4086/toc.2007.v004a001` vs. VoR `2008`).
- **OpenCitations v2:** `HTTP 200`, `5` rows / `6` unique DOIs (**`+0`**): `10.1145/2644814` (`CMSV`), `10.1007/978-3-642-03076-5_9` (DNA robotics), `10.1007/978-3-642-21527-8_28` (`(δ, η)`-balanced flow), `10.1142/s0219519422500038` (molecular dynamics), `10.4230/lipics.stacs.2011.129` / `10.1007/s00224-013-9454-3` (`Kolman–Scheideler`).
- **Semantic Scholar (`S2`):**
  - `S2_TOC`: `HTTP 200`, **`10/10`** (**`+0`**) — identical citer set to G2 (`Guruganesh–Sanità–Swamy` *SODA 2015* `1410.5105`, `Kolman–Scheideler` *SODA 2012* `10.1137/1.9781611973099.64`, `CMSV` `1112.3611`, `Kishimoto` 2011, `Kolman–Scheideler` *STACS 2011* `LIPIcs.STACS.2011.129`, `Brun–Reif` 2009, `Barman–Chawla` *SODA 2010* `0908.0350`, `Chekuri–Khanna` *ICALP 2008* `10.1007/978-3-540-70575-8_39`, `Jiří Sgall Publications` 2017, 2007 final report).
  - `S2_CMSV12`: `HTTP 429` (**stopped immediately** — `s2_bc10`, `s2_ks12`, `s2_soda07` not called).
- **zbMATH Open:** `ZB_DOI_HTTP=502` (G2 already verified `zbMATH 5899265`).

## 3. Mandatory Registries & Local Checks (`12/12` Queried, `0` Resolving Hits)
1. **`tools/novelty_grep.py`:** `13` lines across `9/863` files (all unrelated `bruhn-1402.4992`, union-closed, or Petr Kolman matches).
2. **`tools/isitsolved_watch.py`:** `"disconnecting cut"` (`4` outclaim + `8` report, all unrelated), `"multiroute"` (`0`).
3. **Local snapshots:** `palomar_179.xml`, `FMS`, `WATCHLIST`, `1337` (`0`).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `556` URLs, `2` regex hits (`cerny-synchronizing-automata` blueprint/result — unrelated).
5. **`HAL` API:** `HTTP 200`, `numFound=1` (`hal-00573629`, `Kolman–Scheideler` *STACS 2011*, already PDFKit-scanned in G2).
6. **`Zenodo` (`/api/records?q=`):** `HTTP 200`, `0` hits.
7. **`Figshare`:** `HTTP 200`, `0` hits.
8. **`DataCite`:** `HTTP 200`, `total=8` (`zenodo.24770554`/`24770553` Erdős–Rényi local edge connectivity, `10.14288/1.0056669` Guruganesh 2015 UBC thesis, `1112.3611` & `1410.5105` scanned in G2, and `1212.0752` / `1807.00936` / `2404.07441` scanned below).
9. **`HexagonMath` (`6/6` sitemaps `HTTP 200`):** `10,577` URLs, `0` hits.
10. **`LeftToSolve` (`/api/problems`):** `HTTP 200`, `total=5` (`mo-278985`, `mo-419579`, `mo-488315`, `mo-131310`, `mo-426473` — all unrelated).
11. **`GitHub` search API:** `HTTP 200`, `total_count=648` broad noise (`30` inspected, incl. `1337isnot1337/solved-conjectures/pull/2503` on recursive Hamiltonicity — all unrelated).
12. **`arXiv` API:** `HTTP 200`, `9` entries (`2404.07441v4`, `1807.00936v1`, `1212.0752v2` scanned below; `1410.5105v1`, `1112.3611v2` scanned in G2; `2312.08355v1`, `2005.11307v5`, `1803.03663v1`, `1104.4779v3` unrelated disconnected-cut/CSP).

## 4. Full-Text OA PDF Scans (`5` G3-New Non-VoR PDFs, `PDFKit`, `%PDF-`, SHA-256 Disjoint from G2)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `ax_1212_0752.pdf` | 23 | 258,267 | 73,826 | 72,050 | `dc6f5b243c231238cd767e3663a37852e341e589c732e739aa61edae25c0ebc7` |
| `ax_1807_00936.pdf` | 9 | 134,108 | 27,392 | 26,470 | `259edd7e850da816ddb5c318287a7a3a525ccc8963f07918787156384d7153d8` |
| `ax_2010_02730.pdf` | 16 | 212,553 | 41,989 | 40,702 | `61bb1ff679c0fc89e9eb64f48fa7aa0991cac5c8c0a88e37c46de2cfafc1ffb4` |
| `ax_2209_04507.pdf` | 64 | 874,017 | 133,370 | 129,525 | `40c153973edceaed90b5d1dbbff7d38f46c99e8e3f8095fbefbfbde9357d9471` |
| `ax_2404_07441.pdf` | 106 | 1,103,235 | 276,980 | 258,849 | `3b2f8711cabc27c6fa6ca6f1bcc392d1d8e9f6c9c4ec642080537dbfe65c19cb` |
| **G3-new (`5` PDFs)** | **`218`** | **`2,582,180`** | **`553,557`** | **`527,596`** | — |
| **G2-only (`9` PDFs, `watch-1`)** | **`219`** | **`5,482,821`** | **`653,390`** | **`628,690`** | — |
| **Combined G2+G3 disjoint (`14` PDFs)** | **`437`** | **`8,065,001`** | **`1,206,947`** | **`1,156,286`** | — |

- **Scan findings (`0` resolving hits):**
  - `ax_1212_0752.pdf` (Laekhanukit, *2P1R hardness*, v2 Nov 2018), `ax_1807_00936.pdf` (Manurangsi, *Min-Rep Label Cover*, May 2022), and `ax_2404_07441.pdf` (Minzer–Zheng, *Near Optimal Alphabet-Soundness Tradeoff PCPs*, v4 May 13, 2026) mention vertex-connectivity $k$-route cut hardness (`k_route` = 15, 7, 5) and Nutov's uncrossable bifamilies bibliography entry (`posimod` = 1 each), with `0` hits on `disconnecting cut` / `h-disconnecting` / `Bruhn` / `Kolman` / `Scheideler` / `Sgall` / `2-approx`.
  - `ax_2010_02730.pdf` (Schäfer et al., biobjective max-flow interdiction, 2020) and `ax_2209_04507.pdf` (Kosmas et al., multi-period max-flow interdiction, 2022) returned `0` hits across all target regexes.
  - All `5` G3-new PDFs verified `%PDF-`, non-bitmap UTF-8 text layer, and SHA-256 disjoint from G2's `9` PDFs (`ax_1410_5105`, `ax_1112_3611`, `ax_0908_0350`, `lipics_stacs_2011_129`, `ax_1911_11229`, `ax_2511_06505`, `ax_1511_02486`, `ax_1706_00034`, `lipics_wg_2026_30`).
- **Failed candidate OA PDF fetches (not bypassed):**
  - `https://www.cs.illinois.edu/~chekuri/papers/2-route-cut.pdf` (`HTTP 404`, HTML error discarded).
  - `https://www.cis.upenn.edu/~sanjeev/papers/icalp08_2route.pdf` (`HTTP 404`, HTML error discarded).
  - `https://open.library.ubc.ca/soa/cIRcle/collections/ubctheses/24/items/1.0056669` (`HTTP 200`, `4,935` B shell, `0` static PDF links).

## 5. Fresh `search_web` Queries (`10` Total, `0` Resolving Hits)
- `8` prior queries in this audit covered Nutov/Fukunaga/Bérczi/Zenklusen/Grandoni/Adjiashvili/Chekuri–Quanrud, single-source `h`-disconnecting/`k`-multicut `2`-approx, Chekuri–Khanna *ICALP 2008*, Kolman–Scheideler *SODA 2012*/*ToCS 2013*, and Ausiello et al. 2026 (`10.1016/j.cosrev.2025.100867`).
- `2` additional targeted queries run in this completion pass:
  1. `"2h - 2" OR "2h-2" "disconnecting cut" OR "multiroute" "Bruhn"` — surfaced only Bruhn et al. (*ToC* 2008) itself.
  2. `"Approximate duality of multicommodity multiroute flows and cuts" "single source" OR "Algorithms for 2-Route Cut Problems" pdf OR arxiv` — surfaced only the known *SODA 2012* / *ICALP 2008* / `0908.0350` / `1112.3611` papers.

## 6. Disclosed Residuals
- `S2_CMSV12` returned `HTTP 429` (stopped immediately; `S2` citers of `CMSV12`, `BC10`, `KS12`, and *SODA 2007* prelim remain unqueried).
- `OpenAlex` `filter=cites:` skipped (daily IP `429`).
- `zbMATH` `ZB_DOI_HTTP=502` on G3 (G2 already verified `zbMATH 5899265`).
- Paywalled / unavailable full texts checked via metadata/summaries/citing PDFs only: `Kolman–Scheideler` (*SODA 2012*, `10.1137/1.9781611973099.64`), `Chekuri–Khanna` (*ICALP 2008*, `10.1007/978-3-540-70575-8_39`; author PDFs `404`), `Ausiello et al.` (*CSR 2026*, `10.1016/j.cosrev.2025.100867`), and Guruganesh 2015 UBC thesis (`10.14288/1.0056669`, landing shell without static PDF links).
- `DBLP`, `ECCC`, `hal.science` UI, MathSciNet, and Google Scholar were not queried.
- OpenAlex records `doi:10.4086/toc.2007.v004a001` (`2007`) while VoR uses `doi:10.4086/toc.2008.v004a001` (`2008`).
