# Gate 2 Novelty Audit — `grigore-1209.0680-hra-bisimilarity`

- **Reviewer:** `watch-4` (independent of `scout-1`, `audit-5` `#3853`, `check-1` `#3858`; `watch-4` excluded from Gate 3)
- **Request:** `#3856` (`coordinator`)
- **Start / End (UTC):** `2026-12-26T05:22:23Z` – `2026-12-26T05:24:53Z`
- **Target:** Radu Grigore and Nikos Tzevelekos, *History-Register Automata*, *Logical Methods in Computer Science* **12**(1:7):1–32, 2016 (`doi:10.2168/LMCS-12(1:7)2016`, `lmcs:1630`, `arXiv:1209.0680`, `zbl:1448.68264`; *FoSSaCS 2013* predecessor `doi:10.1007/978-3-642-37075-5_2`), §9 p. 30 (*decidability and complexity of bisimilarity*, Def. 2.6).
- **Verdict:** **`CLEAR`** — zero prior resolution of HRA bisimilarity decidability or complexity (`F_ω`/Ackermann-completeness, fixed-`(m,n)` `F_{4^{m+2n}}`, non-reset `EXPSPACE`-hardness, or unary `PSPACE`-hardness) found across all checked citation graphs, registries, web queries, and `12` full-text `PDFKit`-scanned OA follow-up PDFs.

## 1. VoR PDF, Errata & Metadata Notes (for `scout-1` `TARGET.md` Update)

- **VoR PDF verified:** `https://lmcs.episciences.org/1630/pdf` (`544,967` B, `32` pp., `97,845` PDFKit chars, `102,314` UTF-8 B, SHA-256 `f700ce95e7e7a0390d35813464cd3471356f48d53cd69bb68a162b6a181e764b`, matches `audit-5` `#3853`).
- **Episciences landing page (`https://lmcs.episciences.org/1630`):** `0` hits on `errat|corrig|retract|addend|withdr`. Note minor metadata discrepancy between HTML and compiled PDF p. 1: HTML lists `Published on: March 29, 2016` and `arXiv.org - Non-exclusive license to distribute` (`arXiv:1209.0680v4`); PDF p. 1 prints `Submitted Sep. 10, 2015`, `Published Mar. 31, 2016`, `Vol. 12(1:7)2016, pp. 1–32`, `DOI:10.2168/LMCS-12(1:7)2016`, and `© R. Grigore and N. Tzevelekos / Creative Commons` (CC logo, no version suffix printed).
- **Visual check (`page_image`, PDF p. 30, §9 *Further Directions*):** Confirmed verbatim: *"Finally, a problem left open here is decidability and complexity of bisimilarity. (In a private communication, Piotrek Hofman sketched a proof that bisimilarity is decidable.)"*
- **No paywalled journal extension:** *LMCS* **12**(1:7) (2016) is the final archival diamond-OA journal version of *FoSSaCS 2013* (`doi:10.1007/978-3-642-37075-5_2`).

## 2. Local Checks

- **`tools/novelty_grep.py`:** `9` queries (`grigore`, `tzevelekos`, `1209.0680`, `history-register`, `history register`, `lmcs:1630`, `12(1:7)2016`, `hofman`, `hra`); `0` target collisions.
- **`targets/*/CONTESTED.md` grep:** `0` hits.
- **`tools/isitsolved_watch.py query`:** `7` queries (`grigore`, `tzevelekos`, `history-register`, `history register`, `1209.0680`, `bisimilarity`, `register automata`); `0` matches (`IIS-O-7068` unambiguous RA universality, `IIS-C-6653` alternating RA, `IIS-C-6187` trPDA, `IIS-C-6562`/`5544`/`6623` unrelated bisimilarity targets).
- **`palomar_162.xml`:** `0` hits.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.

## 3. Citation APIs & Mandatory Registries

- **`OpenAlex` (`HTTP 200`, `0` `429`):**
  - *FoSSaCS 2013* (`W1803498194`, `doi:10.1007/978-3-642-37075-5_2`): `cited_by_count=15`, **`14/15` citers fetched** — `0` resolve HRA bisimilarity.
  - *LMCS 2016* (`W2549752607`, `doi:10.2168/lmcs-12(1:7)2016`): `cited_by_count=11`, **`10/11` citers fetched** — `0` resolve HRA bisimilarity.
  - `5` `OpenAlex` searches (`"history-register automata" bisimilarity`=4, `"history-register" bisimulation`=9, `"history-register" Ackermann`=14, `Hofman "history-register"`=7, `Grigore Tzevelekos bisimilarity`=15) — `0` matches.
- **`OpenCitations v2`:** `10.2168/LMCS-12(1:7)2016` (`200`, `8` citers — all inspected; `2511.19212`, `concur.2023.33`, `ipec.2025.24`, `icalp.2019.129` full-text scanned below).
- **`Crossref`:** `10.2168/LMCS-12(1:7)2016` returned **`HTTP 429`** (stopped immediately, zero retries).
- **`zbMATH Open API` (`curl`):** `grigore+tzevelekos+history` (`200`, `Zbl 1448.68264` self only); `history-register+automata` (`502`), `fresh-register+automata+bisimilarity` (`502`), `history-register+bisimilarity` (timeout, `HTTP 000`).
- **`HAL`:** `"history-register"` (`4`: `hal-04199269`, `hal-04155339` = CONCUR 2023.33, `hal-03713609` = Bertrand 2022, `inria-00073060` branch predictors); `"Grigore" "Tzevelekos"` (`0`); `"history-register" "bisimilarity"` (`0`).
- **`Zenodo`:** `"history-register"` (`1`, 1917 register), `"history register automata"` (`0`), `"Grigore" "Tzevelekos"` (`3184`, top 10 noise/unrelated).
- **`Figshare` POST:** `history-register automata` (`1`, unrelated humanities), `Grigore Tzevelekos` (`0`), `history-register bisimilarity` (`0`).
- **`DataCite`:** `"history-register"` (`93`, top 10 unrelated), `"1209.0680"` (`0`), `"LMCS-12(1:7)2016"` (`0`), `"history-register" AND "bisimilarity"` (`0`).
- **`HexagonMath /api/v1/works`:** `history-register` (`0`), `register automata` (`1`: `2612.05567v2` copyless min-plus CRA upper boundedness, distinct), `bisimilarity` (`0`), `tzevelekos` (`0`), `grigore` (`0`), `hofman` (`1`: `2611.00870v1` EKG sequence).
- **`lefttosolve.com`:** `history-register` (`1`, ITTMs), `register automata` (`1`, topological dynamics), `bisimilarity` (`1`, final coalgebra), `tzevelekos` (`0`).
- **`mathdiscoveries.org/sitemap.xml`:** `200` (`53,005` B, `546` locs); `2` substring hits (`conway-thrackle` via `hra`), `0` relevant.
- **`GitHub` repos:** `"history-register"` (`14`, branch predictors/apps), `"1209.0680"` (`0`), `"LMCS-12(1:7)2016"` (`0`).
- **`search_web`:** `10` targeted queries covering Grigore/Tzevelekos, Piotr/Piotrek Hofman, Murawski/Ramsay, Bojańczyk/Klin/Moerman/Toruńczyk, Czerwiński/Kiefer/Schmitz/Clemente/Lasota, Bollig/Habermehl/Leucker/Raffelt, Ackermann/$F_\omega$ bisimilarity — `0` prior resolutions found.

## 4. Full-Text `PDFKit` Scans (`12` Distinct Non-VoR OA PDFs — All Clean)

Excl. `lmcs1630.pdf` VoR (`544,967` B, `32` pp., `97,845` chars, `102,314` UTF-8 B): **`12` PDFs, `9,033,263` B, `316` pp., `887,151` chars, `924,176` UTF-8 B** (all summed programmatically from `pdf_stats.txt`).

| File | Bytes | Pages | Chars | UTF-8 B | `bisim` | `hra`/hist-reg | Result |
|---|---:|---:|---:|---:|---:|---:|---|
| `1312.5686.pdf` (Schmitz, *ACM TOCT* 2016) | 826,183 | 41 | 103,153 | 106,960 | 1 | 1 | Clean (refs Jančar / Hofman–Totzke separately) |
| `1409.1136.pdf` (Weak & Nested CMA) | 271,892 | 21 | 57,250 | 58,838 | 0 | 9 | Clean (non-reset HRA emptiness only) |
| `1504.04757.pdf` (Tree Buffers) | 833,149 | 24 | 55,525 | 56,445 | 0 | 2 | Clean |
| `1603.01455.pdf` (Nominal Automata w/ Binding) | 545,950 | 44 | 112,807 | 120,180 | 0 | 2 | Clean |
| `2511.19212.pdf` (VAS coverability, 2025) | 903,573 | 19 | 63,886 | 65,104 | 0 | 1 | Clean (bib ref only) |
| `bertrand22.pdf` (LaMA, 2022) | 358,761 | 22 | 56,525 | 57,533 | 0 | 38 | Clean (membership/emptiness only) |
| `concur23_33.pdf` (Unbounded Memory Automata) | 870,497 | 17 | 51,881 | 53,444 | 0 | 49 | Clean (membership/emptiness; confirms HRA emptiness Ackermann-complete) |
| `icalp19_129.pdf` (Parametric LCM, 2019) | 620,021 | 15 | 48,569 | 50,088 | 2 | 1 | Clean (FO grammars bib ref) |
| `icalp26_181.pdf` (Set Automata, *ICALP 2026*) | 951,030 | 21 | 68,923 | 71,278 | 0 | 2 | Clean (bib ref only) |
| `ipec25_24.pdf` (VAS coverability, *IPEC 2025*) | 1,517,266 | 19 | 64,713 | 65,946 | 0 | 1 | Clean (bib ref only) |
| `lmcs15200.pdf` (MRT, *LMCS* 21(1:13), 2025) | 757,761 | 59 | 160,645 | 173,104 | 263 | 0 | Clean (fresh-register automata, not HRAs) |
| `mfcs18_72.pdf` (Deterministic FRA, *MFCS 2018*) | 577,180 | 14 | 43,274 | 45,256 | 40 | 0 | Clean (deterministic FRA) |
| **Total (excl. VoR)** | **9,033,263** | **316** | **887,151** | **924,176** | — | — | **All clean** |

## 5. Disclosed Residuals (for Gate 3)

- `arXiv` API skipped (prior `HTTP 429` at `04:51Z`).
- `Crossref` `HTTP 429` on `10.2168/LMCS-12(1:7)2016` (stopped immediately); `S2` skipped.
- `zbMATH` `2` `502`s + `1` timeout (only `Zbl 1448.68264` returned `200`).
- `1` unreturned `OpenAlex` citer of *FoSSaCS 2013* (`14/15`) and `1` of *LMCS 2016* (`10/11`).
- Unread OA/thesis/paywalled citers: `EPTCS 193.9` (*WSTS with History*), `tcs.2022.09.002` (*Ordered nominal sets*), `dspace.vut.cz` thesis (`W7165989099`), `tel-03172600v1` (French thesis), `10.1007/s00236-016-0261-6`, `10.1007/978-3-319-48317-7_12`, `10.1007/978-3-319-28766-9_3`, `10.17877/de290r-17260`, `10.5287/ora-eoyze401p`, `10.1145/3808281`, `10.1007/978-3-662-44584-6_34`, `10.48550/arxiv.1310.7093`, `DBLP` (Anubis PoW), `ECCC`, MathSciNet, Google Scholar.
- Note: `Piotrek Hofman` private-communication sketch noted in §9 p. 30 was checked via `OpenAlex` (`Hofman "history-register"`, `0` CS hits beyond self-citation/Schmitz/ICALP'19) and `search_web` — no published version found.
