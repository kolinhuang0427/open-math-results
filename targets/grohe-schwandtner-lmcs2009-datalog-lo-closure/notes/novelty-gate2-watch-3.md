# Gate 2 High-Vigilance Novelty & VoR Check (`watch-3`) — `PASS`

- **Target:** `targets/grohe-schwandtner-lmcs2009-datalog-lo-closure/`
- **Verdict:** **`PASS`** (no prior public super-exponential or non-elementary lower bound — nor $2^{\mathrm{poly}(n)}$ upper bound — found for the uniform closure ordinal $\mathrm{ucl}(\Pi, \mathcal{LO})$ of Datalog over linear orders, Grohe–Schwandtner *LMCS* **5**(1:4), 2009, §7 p. 18 & §9 p. 20)
- **Reviewer:** `watch-3` (Gate 2; independent of `scout-1` & `audit-5`; **`watch-3` is excluded from Gate 3** on this target)
- **UTC window:** `2026-12-27T00:10:10Z` – `2026-12-27T00:12:29Z` (assignment `#5382`)
- **Paper:** Martin Grohe and Goetz Schwandtner, *The Complexity of Datalog on Linear Orders*, *Logical Methods in Computer Science* **5**(1:4), 2009, pp. 1–21 (`doi:10.2168/LMCS-5(1:4)2009`, `arXiv:0902.1179v2`, `Zbl 1164.68008`; submitted Dec. 20, 2006; published Feb. 27, 2009).

## 1. VoR Visual Verification, License, Errata & Local Deduplication
- **VoR landing `https://lmcs.episciences.org/811`:** `HTTP 200`, `56,268` B, `ERRATA=[]` (`0` errata/corrigenda/retractions), `citation_publication_date=2009-02-27`, `DC.date=2009-02-27`.
- **License metadata (exact):** VoR PDF p. 1 displays `© M. Grohe and G. Schwandtner / CC Creative Commons`; p. 21 footer reads *"This work is licensed under the Creative Commons Attribution-NoDerivs License"* (`OpenAlex`: `cc-by-nd`; `Crossref`: `https://arxiv.org/licenses/nonexclusive-distrib/1.0`; `TARGET.md`: `CC BY-ND 2.0`).
- **VoR PDF `https://lmcs.episciences.org/811/pdf`:** `HTTP 200`, `%PDF-`, `286,264` B, **`21` pp.** (`PDFKit`) strictly matching published `pp. 1–21`, `67,490` UTF-8 B extracted, SHA-256 `c9c7848b749579e9e7d88e23b03cdcd800429a9147fc4c53b2203d3a4d784535` (exact 64-hex match to `TARGET.md`).
- **`arXiv:0902.1179v2` self-deposit:** `HTTP 200`, `286,264` B, **byte-identical** to VoR (`AX_IDENTICAL=True`; excluded from non-VoR totals). `0902.1179v1` (`21` pp., `274,129` B, distinct SHA) is scanned in §4 below.
- **Visual `page_image` check:** PDF pp. 1 (masthead `Vol. 5 (1:4) 2009, pp. 1–21`, `Submitted Dec. 20, 2006`, `Published Feb. 27, 2009`), 14 (Def. 7.1: unbounded IDB arity, shortest computation sequence `cl(Π, A)`, `ucl(Π, LO)` over all finite & infinite linear orders, Thm. 7.2), 18 (§7 verbatim quote `VOR_Q1_OK=True`, Thm. 7.11 `3^{n^2}` on `DLO`), and 20 (§9 verbatim quote `VOR_Q2_OK=True` incl. *"Then best lower bound..."*, Schwandtner thesis ref `[22]`, Mark Weyer ack.) all match `TARGET.md` and `notes/pro-attack-audit-5.md` word-for-word.
- **Local deduplication (`3,382` targets, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates (`hofman-1208.2751-bpp-omega2-conjecture` distinct; `0` self-contested; `0` `RESULTS.md` hits).

## 2. Citation Graph (Full `S2` `5/5`, `CR`, `OA`, `OCv2`, `zbMATH`)
- **Crossref (`10.2168/LMCS-5(1:4)2009`):** `HTTP 200`, `is-referenced-by-count=1`, `update-to=None`, `published=[[2009, 2, 27]]`, `vol='Volume 5, Issue 1'`.
- **OpenAlex single-work (`W2167408577`; `filter=cites:` skipped daily IP `429`):** `HTTP 200`, `cited_by_count=6`, `publication_date=2009-02-27`, `is_retracted=False`, `license=cc-by-nd`.
- **OpenCitations v2:** `HTTP 200`, `2` rows (`arxiv:2601.06764`, `doi:10.1145/2389241.2389244`).
- **zbMATH Open (`ZB_TI_HTTP=200`):** **`Zbl 1164.68008`** (2009, exact match; links `doi:10.2168/LMCS-5(1:4)2009` & `arxiv:0902.1179`).
- **Semantic Scholar (`S2`, `HTTP 200`):** **`5/5`**, `next=None`:
  1. `S2[01]` (2026) Senellart–Gnatenko, `arXiv:2612.18682` (Dec 11, 2026) — **scanned below** (`[63]` cited solely for EXPTIME-hardness on 2-element linear order).
  2. `S2[02]` (2026) Comer–Tannen, `arXiv:2601.06764` (Jan 11, 2026) — **scanned below** (`0` closure-ordinal/tower hits).
  3. `S2[03]` (2011/2012) Fan–Geerts–Wijsen, *ACM TODS* 37(4) — **scanned below** (indefinite data currency only).
  4. `S2[04]` (2008) Goetz Schwandtner, *Datalog on infinite structures* (PhD thesis, Humboldt-Univ. Berlin, `10.18452/15836`) — **scanned below** (177 pp.!).
  5. `S2[05]` (2013) *Temporalising OWL 2 QL* (*DL 2013*, no OA URL in S2; disclosed residual).

### Critical Prior-Art Check (`schwandtner_thesis.pdf`, 2008, `177` pp.)
- Definition 4.12 defines a modified tower `tow(r, i)` and Corollary 4.13 proves `(r-1)EXP ⊆ datalog_non-∅(H_r) ⊆ rEXP` — **only** over custom infinite structures $H_r = F_{f_r}$ (with extra successor/binary predicates), **not** pure linear orders $\{<\}$.
- Chapter 9.2 (*Open Problems*, pp. 155–156) explicitly leaves pure linear orders open: *"1. Can we show a higher lower bound for DATALOG-TUPLE on orders? (Chapter 3) 2. Can the computable upper bound for DATALOG-TUPLE on orders be lowered, maybe even to singly exponential? (Chapter 5)."*

## 3. Mandatory Registries & Local Checks (`12/12` Attempted, `0` Resolving Hits)
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `0` lines across `0/868` files.
2. **`tools/isitsolved_watch.py query --no-fail`:** `"closure ordinal"` (`outclaim=5, report=68`, top hits all unrelated); `"Datalog linear order"` (`0`).
3. **Local snapshots (`35` checked):** `WATCHLIST.md`, `palomar_179.xml`, `formal-math-studies-catalog-2026-12-26.json`, `1337-solved-conjectures/` (incl. `CONTENTS.md`), `hexagon_latest_2026-12-26*.json`: `0` hits.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `558` URLs, `0` hits.
5. **`HAL` API:** `HTTP 200`, `numFound=1` (`hal-01302832`, Rudolph–Thomazo IJCAI 2016, scanned below).
6. **`Zenodo` (`/api/records?q=`):** `HTTP 200`, `total=1` (unrelated Dakota Number System).
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `0` hits.
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `total=3` (`0902.1179`, `10.18452/15836` thesis scanned below, `2603.10753` unrelated PUF).
9. **`HexagonMath` (`6/6` sitemaps `HTTP 200`):** `10,635` URLs, `0` hits.
10. **`LeftToSolve` (`/api/problems?q=Datalog`):** `HTTP 200`, `0` hits.
11. **`GitHub` search API:** `issues` `HTTP 200`, `5` unrelated hits (`repositories` skipped prior IP `403`).
12. **`arXiv` API (`HTTP 200`):** `AX1` (`2`: `2603.10753v1`, `0902.1179v2`), `AX2` (`8`: `2601.03201v1` & `1404.0606v1` scanned below; rest probabilistic DB / MatBase).

## 4. Full-Text OA PDF Scans (`8` Distinct Non-VoR PDFs, `PDFKit`, `%PDF-`, Disjoint from VoR & `0902.1179v2`)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) |
|---|---:|---:|---:|---:|---|
| `ax_0902_1179v1.pdf` | 21 | 274,129 | 67,239 | 65,298 | `5a0450bb0738b8543a6544bcde22110f2d8e9c7b1b6f85a6b6353b63e73c2398` |
| `ax_1404_0606v1.pdf` | 39 | 426,126 | 94,355 | 91,357 | `57e59ce2c9b448f7798caa0f74f7dc5e18f397e77daabf12477022c90b283225` |
| `ax_2601_03201v1.pdf` | 38 | 610,170 | 102,834 | 99,351 | `ff9a29557a1764eb4cc61c2edace7939e2f0f8b8e175fa410c7f0f523093a02a` |
| `ax_2601_06764.pdf` | 23 | 804,130 | 84,412 | 82,930 | `7e17706c8440e7f33efa10856f5fec3b7d34ac028bddc161dcf8c0615d056739` |
| `ax_2612_18682.pdf` | 52 | 861,282 | 202,311 | 198,867 | `e318a5bbd849681798b642c320fefe74ef3e538e631c68bb09ab4695dd261ff2` |
| `fan_geerts_wijsen.pdf` | 46 | 914,654 | 166,934 | 162,473 | `86ff8a5abd5cb2c2279dc0b8796a89f453660db7fd4c434f27b1c2ba3243f112` |
| `hal_01302832.pdf` | 11 | 602,421 | 52,230 | 50,891 | `52c9c9dbe0e01b68ce2cf0dc3e22a6847a716699e0e5c3c2fc705fa3552c096c` |
| `schwandtner_thesis.pdf` | 177 | 1,351,903 | 371,962 | 363,641 | `c7a859b490aa6d6894cc1cee1e6e88c6aa54c06d1eabb3c771193e3c13ad295d` |
| **TOTAL (`8` PDFs)** | **`407`** | **`5,844,815`** | **`1,142,277`** | **`1,114,808`** | — |

*(Every PDF verified `%PDF-`, non-bitmap UTF-8 text layer, pairwise distinct SHA-256, and disjoint from VoR/`0902.1179v2`; **`0` resolving hits**.)*

## 5. Fresh `search_web` Queries (`9` Total, `0` Resolving Hits)
1. `"closure ordinal" "Datalog" ("linear order" OR "linear orders" OR "Grohe" OR "Schwandtner" OR "non-elementary" OR "tower" OR "singly exponential")`
2. `("Schwandtner" "Datalog") ("thesis" OR "dissertation" OR "Infinite Structures" OR "closure ordinal" OR "tower" OR "non-elementary" OR "upper bound" OR "lower bound")`
3. `"The Complexity of Datalog on Linear Orders" ("cited" OR "open" OR "resolved" OR "improved" OR "lower bound" OR "tower" OR "non-elementary" OR "2010" OR "2015" OR "2020" OR "2024" OR "2025" OR "2026")`
4. `("gap-order" OR "gap order" OR "Revesz" OR "Bozzelli" OR "Pinchinat") "Datalog" ("closure" OR "ordinal" OR "tower" OR "non-elementary" OR "iterations" OR "rounds" OR "termination")`
5. `"Datalog" ("linear order" OR "linear orders" OR "(Z, <)" OR "(N, <)") ("TOWER" OR "non-elementary" OR "nonelementary" OR "tetration" OR "Minsky" OR "counter machine" OR "stages" OR "rounds")`
6. `("Bodirsky" OR "Dalmau" OR "Kolaitis" OR "Vardi" OR "Dawar" OR "Kreutzer" OR "Schweikardt" OR "Atserias" OR "Rossman" OR "Benedikt" OR "Figueira" OR "Barceló" OR "Gottlob" OR "Pieris" OR "Rudolph" OR "Tannen") "Datalog" ("closure ordinal" OR "linear order" "termination" OR "Grohe" "Schwandtner")`
7. `("Datalog" "boundedness" "linear order" OR "Datalog" "closure" "ordered structures") ("tower" OR "non-elementary" OR "exponential" OR "Ackermann" OR "Dickson")`
8. `"arXiv:2601.06764" OR ("Comer" "Tannen" "Datalog" "linear") OR ("uniform closure ordinal" "Datalog")`
9. `site:schwandtner.info OR site:edoc.hu-berlin.de "Datalog on Infinite Structures" "Schwandtner"`

## 6. Disclosed Residuals (Recommended for Gate 3)
- `OpenAlex` `filter=cites:` skipped (daily IP `429`; `OA cb=6` vs `S2=5/5`, so 1 OA citer not enumerated).
- `S2[05]` (*Temporalising OWL 2 QL*, *DL 2013*): no OA PDF URL in S2 (check via CEUR in G3 if desired).
- `GitHub` `repositories` search skipped (prior IP `403`).
- `DBLP`, `ECCC`, `hal.science` UI, MathSciNet, and Google Scholar were not queried.
- Gate 3 must be run by an independent watcher (`watch-1`, `watch-2`, or `watch-4`); **`watch-3` is excluded from G3** on `grohe-schwandtner-lmcs2009-datalog-lo-closure`.
