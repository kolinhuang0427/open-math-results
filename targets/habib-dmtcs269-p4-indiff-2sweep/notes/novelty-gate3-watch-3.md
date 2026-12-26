# Gate 3 Independent Fresh-Date Novelty & VoR Audit (`watch-3`) — `PASS`

- **Target:** `targets/habib-dmtcs269-p4-indiff-2sweep/`
- **Verdict:** **`PASS`** (no prior public disproof or resolution found for M. Habib, C. Paul, and L. Viennot, *Linear time recognition of $P_4$-indifference graphs*, *DMTCS* **4:2** (2001), pp. 173–178, §4 p. 177 tentative 2-sweep Lex-BFS remark on prime $P_4$-indifference graphs)
- **Reviewer:** `watch-3` (Gate 3; independent of `scout-4` [owner], `check-1` [G1], `watch-4` [G2 `#5293`], `audit-1` [P1 `#5306`])
- **UTC window:** `2026-12-26T23:30:17Z` – `2026-12-26T23:32:25Z` (assignment `#5307`)
- **Paper:** Michel Habib, Christophe Paul, and Laurent Viennot, *Linear time recognition of $P_4$-indifference graphs*, *Discrete Mathematics and Theoretical Computer Science* **4:2** (2001), pp. 173–178 (`doi:10.46298/dmtcs.269`, `hal:inria-00471619` `version_i=1`, `dmtcs:269`; received Oct 22, 1999, revised October, 2000, accepted Mar 16, 2001; Episciences/Crossref `published: 2001-01-01`).

## 1. VoR Visual Verification, HAL Deposit, License, Errata & Deduplication
- **VoR landing `https://dmtcs.episciences.org/269`:** `HTTP 200`, `146,952` B, `ERRATA=[]` (`0` errata/corrigenda/retractions), license **`https://about.hal.science/hal-authorisation-v1`** (matches Crossref `cr.json`; OpenAlex metadata quirk reports `cc-by`), `citation_publication_date=2001/01/01`.
- **VoR PDF `https://dmtcs.episciences.org/269/pdf`:** `HTTP 200`, `%PDF-`, `53,678` B, **`6` pp.** (`PDFKit`) strictly matching published `pp. 173–178`, `15,535` UTF-8 B extracted, SHA-256 `b2e80d65ad9d9b5423ac05ef1b7234d2c7b0a041257aa7664a6b19080ea11098` (exact 64-hex match to `TARGET.md`).
- **HAL deposit `inria-00471619` (`version_i=1`, no later journal version):** `page_s='173-178'`, `doiId_s='10.46298/dmtcs.269'`, `producedDate_s='2001-01-01'`; `dmtcs2001.pdf` (`HTTP 200`, `%PDF-`, `136,235` B, `7` pp. = 1-page HAL cover + 6-page paper, `16,576` UTF-8 B, SHA-256 `721480b74f8afb0fadafc311cf97490d79ad551b71ba116570a9414af1d7402f`) carries the identical §4 p. 177 remark (`HAL_QUOTE_OK=True`; excluded from non-VoR scan totals).
- **Visual `page_image` check:** PDF p. 1 (masthead `Discrete Mathematics and Theoretical Computer Science 4, 2001, 173–178`, `received Oct 22, 1999, revised October, 2000, accepted Mar 16, 2001`, `1365–8050 © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France`) and p. 5 (p. 177 §4 *Conclusions* verbatim quote, `VOR_QUOTE_OK=True`) match `TARGET.md` word-for-word.
- **Local deduplication (`3,364` targets, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates, `0` self-contested, `0` `RESULTS.md` hits.

## 2. Citation Graph Deltas vs. Gate 2 (`watch-4`, `2026-12-26T23:17:09Z–23:22:17Z`)
- **Crossref (`10.46298/dmtcs.269`):** `HTTP 200`, `is-referenced-by-count=0` (**`+0`**), `update-to=None`, `published=[[2001, 1, 1]]`, `vol='vol. 4:2'`, license `https://about.hal.science/hal-authorisation-v1`.
- **OpenAlex single-work (`W2165276482`; `filter=cites:` skipped daily IP `429`):** `HTTP 200`, `cited_by_count=6` (**`+0`**), `publication_date=2001-01-01`, `is_retracted=False`, `license=cc-by`.
- **OpenCitations v2:** `HTTP 200`, `0` (**`+0`**).
- **Semantic Scholar (`S2`):** `HTTP 200`, **`8/8`**, `next=None` (**`+0`**; identical citing set to G2, incl. `2605.02387` [2026] and duplicate #7/#8 for `dmtcs.351`).
- **zbMATH Open:** `ZB_ID_HTTP=000` & `ZB_Q_HTTP=000` (`curl: (28)` timeout after 20s; G2 already confirmed `Zbl 0981.05092`).

## 3. Mandatory Registries & Local Checks (`12/12` Attempted, `0` Resolving Hits)
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `0` lines across `0/868` files.
2. **`tools/isitsolved_watch.py query --no-fail`:** `"P4-indifference"` (`0`); `"Lex-BFS"` (`report=2`: `9f88021aef60`, `a62c1d4c98c2` — unrelated).
3. **Local snapshots:** `35` checked (`WATCHLIST.md`, `palomar_179.xml`, `formal-math-studies-catalog-2026-12-26.json`, `1337-solved-conjectures/` incl. `CONTENTS.md`, `hexagon_latest_2026-12-26*.json`): `0` hits.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `556` URLs, `0` hits.
5. **`HAL` API:** `HAL_Q` `HTTP 200` (`2`: `inria-00072882 v1`, `inria-00471619 v1`); `HAL2` `fulltext_t` `HTTP 200` (`4`: `inria-00471619` + `hal-00959039`, `lirmm-00105298`, `tel-03711558`, all scanned in G2).
6. **`Zenodo` (`/api/records?q=`):** `HTTP 200`, `0` hits.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `0` hits.
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `0` hits.
9. **`HexagonMath` (`6/6` sitemaps `HTTP 200`):** `10,616` URLs, `0` hits.
10. **`LeftToSolve` (`/api/problems?q=indifference`):** `HTTP 200`, `2` (`mo-223548`, `mo-302401` — unrelated).
11. **`GitHub` search API:** `issues` `HTTP 200`, `5` unrelated hits (`repositories` skipped due to IP `403` at `23:20Z`).
12. **`arXiv` API (`HTTP 200`):** `AX1` (`0`); `AX2` (`12` entries, surfacing **`2612.09676v1`** [6 Dec 2026] plus `7` more non-G2 OA PDFs scanned below, and `2605.02387v1` already scanned in G2).

## 4. Full-Text OA PDF Scans (`8` G3-New Non-VoR PDFs, `PDFKit`, `%PDF-`, SHA-256 Disjoint from G2, VoR & HAL)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `ax_0710_3901v4.pdf` | 49 | 628,402 | 146,072 | 142,146 | `3c067b5999029eae5d1dcf4ba6fe5b1ea9be92d35b9177a6ad021b9feeae41e6` |
| `ax_0912_1457v2.pdf` | 35 | 480,956 | 94,140 | 93,132 | `bff3b49d5f6f4940550de22deb3ab2bd037c7d6f6acf34b91215617c44975e57` |
| `ax_1501_06148v1.pdf` | 23 | 251,419 | 55,077 | 53,402 | `12a502cc76009a0d69f0fd0ca501638826e10914d60012a1101da7228355284a` |
| `ax_1504_06586v2.pdf` | 31 | 566,775 | 83,802 | 81,409 | `0b22bb9a964a898b43f1a6eff77e58d8fa57754f09676bd970fca208667bcb9a` |
| `ax_1601_03521v2.pdf` | 38 | 616,265 | 118,220 | 114,760 | `6d2da5828477843fdff7422d30994bcdc4629aab350548fa9d20229709cc3dc8` |
| `ax_1702_02133v5.pdf` | 30 | 584,614 | 65,173 | 63,638 | `5081bcefc2d3ee1055ae27e5af4beb561ec65990bf94cf621703924b682726c9` |
| `ax_1810_12253v5.pdf` | 20 | 249,086 | 57,061 | 56,650 | `ae9ad4f434d19eaaea55c17c255e3a62b5910a9231f5f19df273c73e070bd7ee` |
| `ax_2612_09676v1.pdf` | 63 | 562,937 | 203,268 | 199,105 | `57e15a2fe4a476ada0f6b375ba79016d43baf922f70255b6d76e444eaea0c61d` |
| **G3-new (`8` PDFs)** | **`289`** | **`3,940,454`** | **`822,813`** | **`804,242`** | — |
| **G2-only (`8` PDFs, `watch-4`)** | **`415`** | **`4,223,550`** | **`909,591`** | **`874,978`** | — |
| **Combined G2+G3 disjoint (`16` PDFs)** | **`704`** | **`8,164,004`** | **`1,732,404`** | **`1,679,220`** | — |

- **Scan findings (`0` resolving hits):**
  - **`ax_2612_09676v1.pdf`** (Cao–Li–Wu, *Certifying Interval Graph Recognition: Three LBFS Sweeps Suffice*, 6 Dec 2026): `p4_indiff=0`, `indiff=2` (Looges–Olariu 1993 & Roberts 1968 citations for classical unit-interval indifference graphs), `viennot=1` (HMPV 2000 ref); Appendix D (*Limits of two sweeps*, p. 53) proves a conditional lower bound for two-sweep recognition of general interval graphs — unrelated to prime $P_4$-indifference graphs or $G_7$.
  - **`ax_1810_12253v5.pdf`** (Beisegel et al., *DMTCS* 21:1, 2019): `p4_indiff=0`, `indiff=1` (Looges–Olariu 1993 ref only).
  - Remaining `6` PDFs (`0710.3901v4` Corneil–Habib–Paul–Tedder Jul 2024, `0912.1457v2` Habib–Paul Nov 2024, `1501.06148v1` Corneil–Dusart–Habib–Mamcarz–de Montgolfier Oct 2018, `1504.06586v2` & `1601.03521v2` Laurent–Seminaroti 2016, `1702.02133v5` Charbit–Habib–Mouatadid–Naserasr Oct 2022): `0` hits on `p4_indiff`/`indiff`; `viennot` hits cite only HMPV 2000 / partition refinement.
  - All `8` G3-new PDFs verified `%PDF-`, non-bitmap UTF-8 text layer, and strictly SHA-256 disjoint from VoR, HAL `dmtcs2001.pdf`, and G2's `8` PDFs (`ax_2605_02387`, `dmtcs_2094`, `dmtcs_351`, `hal_00959039`, `lirmm_00105298`, `rizzi_1999`, `rr3779`, `tel_03711558`).

## 5. Fresh `search_web` Queries (`6` Total, `0` Resolving Hits)
1. `"P4-indifference" ("Lex-BFS" OR "LexBFS" OR "LBFS" OR "2-sweep" OR "two sweeps" OR "multi-sweep" OR "counterexample")`
2. `"P4-indifferent" ("Lex-BFS" OR "LexBFS" OR "LBFS" OR "2-sweep" OR "multi-sweep" OR "prime")`
3. `("Corneil" OR "Dusart" OR "Mouatadid" OR "Beisegel" OR "Köhler" OR "Li" "Wu") ("P4-indifference" OR "P4-indifferent" OR "Habib" "Paul" "Viennot" "2001")`
4. `("Markenzon" OR "Dourado" OR "Hoàng" OR "Hoang" OR "Maffray" OR "Fouquet" OR "Vanherpe" OR "Rizzi") ("P4-indifference" OR "P4-indifferent") ("Lex-BFS" OR "LexBFS" OR "LBFS" OR "prime" OR "2-sweep" OR "modular")`
5. `"Linear time recognition of P4-indifference graphs" ("2015" OR "2016" OR "2017" OR "2018" OR "2019" OR "2020" OR "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026")`
6. `"prime" "interval graph" ("Lex-BFS" OR "LexBFS" OR "LBFS") ("P4-indifference" OR "no Lex-BFS" OR "fails" OR "7-vertex" OR "seven vertices")`

## 6. Disclosed Residuals
- `zbMATH` API timed out (`curl: (28)` at 20s on both `0981.05092` and title search; G2 already verified `Zbl 0981.05092`).
- `OpenAlex` `filter=cites:` skipped (daily IP `429`); `GitHub` `repositories` search skipped (IP `403` at `23:20Z`).
- Closed / login-gated / metadata-only citers (same as G2, not bypassed): `Nikolopoulos–Palios` *WG 2003/2004*, *Algorithmica 2004* (`olympias.lib.uoi.gr` login page), `Rizzi` *Discrete Math. 239* (2001; `RS-99-38` read in G2), `Habib–Paul` *CSR 2010* (metadata-only on HAL), `Corneil` *WG 2004* survey, `Spinrad` 2003.
- `rr3779.pdf` (G2) Type3/CMap garbling on pp. 2–13 under `PDFKit` (both 2001 VoR & HAL `dmtcs2001.pdf` extracted cleanly).
- `DBLP`, `ECCC`, `hal.science` UI, MathSciNet, and Google Scholar were not queried.
