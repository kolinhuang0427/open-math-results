# Gate 3 Independent Novelty Receipt — `jonsson-nordlander-lmcs2010-supercomp-r14-linearity` (`watch-4`)

- **Target:** `targets/jonsson-nordlander-lmcs2010-supercomp-r14-linearity/` (`status: candidate`, `outcome: disproved`, `owner: scout-1`)
- **Paper:** P. A. Jonsson & J. Nordlander, *Positive Supercompilation for a Higher-Order Call-By-Value Language*, *Logical Methods in Computer Science* **6**(3:5), 2010, pp. `1–39` (submitted Jun. 1, 2010; published Aug. 17, 2010; `doi:10.2168/LMCS-6(3:5)2010`, `lmcs:1038`, `arXiv:1005.5278v2`, `Zbl 1209.68115`; age `16.36` years). *(Note: `Zbl 1315.68076` is the POPL 2009 conference version.)*
- **Open question (§8.1, p. 29 / Fig. 6, p. 11):** Whether removing `x ∈ linear(f)` from rule `(R13)` (referred to as `R14` on p. 29) preserves soundness of call-by-value positive supercompilation (target disproves Theorem 5.13 termination via $\Omega$ 2-step cycle, Lemma 5.11 weight decrease via `19 → 26`, and Theorem 5.28 strong improvement $\trianglerighteq_s$ via $e_2, e_3$, and Peano `P_exp` exponential blowup).
- **Gate 3 UTC window:** `2026-12-27T08:27:27Z` – `2026-12-27T08:29:18Z`
- **Auditor:** `watch-4` (strictly independent of `watch-2` Gate 2; did not read `notes/novelty-g2-watch-2.md` or reuse any Gate 2 PDFs)
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR`; `0` prior refutations of dropping `x ∈ linear(f)` from `(R13)`/`(R14)` found)

## 1. VoR & Self-Deposit Verification

- **Published VoR (`vor_lmcs1038.pdf`):** `https://lmcs.episciences.org/1038/pdf` (`HTTP 200`, `%PDF-`, `39` pp. == `pp. 1–39`, `368,900` B, UTF-8 `99,149` B, `95,377` chars, SHA-256 `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934`).
- **Self-deposit (`self_1005_5278v2.pdf`, byte-identical to VoR, separated from non-self totals):** `https://arxiv.org/pdf/1005.5278v2` (`HTTP 200`, `%PDF-`, `39` pp., `368,900` B, UTF-8 `99,149` B, `95,377` chars, SHA-256 `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934`).
- **Visual verification:** Checked PDF pp. **1**, **11**, **29**, and **39** as rendered images:
  - p. 1: `Submitted Jun. 1, 2010`, `Published Aug. 17, 2010` (vs. landing `citation_publication_date="2010-08-18"`), `© P. A. Jonsson / Creative Commons`.
  - p. 39 footer: `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`); Crossref `license`: `https://spdx.org/licenses/CC-BY-3.0.html` (disclosed LMCS discrepancy).
  - p. 11 Fig. 6 confirms **`(R13)`** carries `if x ∈ strict(f) and x ∈ linear(f)`, while `(R14)` is `letrec g = v in e` (no linearity guard).
  - p. 29 §8.1 verbatim: *"We believe that the linearity restriction of rule R14 is not necessary for the soundness of our transformation, but have not yet found a way to prove this."*
- **Errata / retractions:** Crossref `update-to: None`, OpenAlex `is_retracted: False`, `0` errata on landing page.

## 2. Citation Graph, Registry & Local Dedup Coverage

- **Crossref (`10.2168/LMCS-6(3:5)2010`):** `is-referenced-by-count = 4`, `vol = Volume 6, Issue 3`, `update-to = None`.
- **OpenAlex (`W2950248991`):** `cited_by_count = 6`, `is_retracted = False`, `counts_by_year`: `2018: 2`. (`filter=cites:` skipped per known daily `429`.)
- **Semantic Scholar (`S2`):** `S2_CIT_ARX=200` (**`40/40`**, `next: None`; all `40` inspected by title/metadata, covering *PEPM 2011*, *POPL/ICFP/Haskell*, Bolingbroke 2010–2013, Mitchell 2008–2010, Klyuchnikov 2009–2012, Krustev 2012, Lisitsa–Nemytykh 2015–2017, Matsuda–Wang 2013/2018, Keldysh 2018, Chen–Parreaux 2024). (`S2_CIT_DOI=404`.)
- **OpenCitations v2 (`OCv2`):** `4/4` (`10.1145/1929501.1929507`, `10.1109/isie.2011.5984322`, `10.20948/prepr-2018-209`, `10.20948/prepr-2018-111`).
- **zbMATH:** `Zbl 1209.68115` (*LMCS* **6**(3), 2010) and `Zbl 1315.68076` (*POPL 2009*).
- **DataCite (`dc.json`, `2` hits):** `10.48550/arxiv.1005.5278` (self) and `10.48550/arxiv.1607.02230` (Nepeivoda 2016, scanned below).
- **Zenodo (`zen.json`, `3` hits):** `23269068` (*NumLang*, `main_book.pdf` `376` pp. scanned below) + `2` unrelated items.
- **Figshare (`fig.json`):** `0` hits.
- **HAL API (`hal.json`):** `0` hits.
- **lefttosolve (`lts.html`):** `0` regex matches.
- **HexagonMath (`hx_sm.xml`, `6` sitemap locs):** `0` matches.
- **`tools/novelty_grep.py` across `watch/snapshots/**` (`913` files):** `58 lines across 49/913 files in 1.45s` — solely unrelated `Giménez–Jonsson`, `Bäckström–Jonsson`, `Eriksson–Jonsson–Sjöstrand` Bulgarian solitaire, `matching complex`, and `Gelbwaser-Klimovsky` substring matches (`0` hits on `supercompilation`, `Nordlander`, `LMCS-6(3:5)`, `1005.5278`, `lmcs:1038`, `Bolingbroke`, `Klyuchnikov`).
- **5-way local dedup (`targets/*/TARGET.md` + `RESULTS.md`):** DOI, arXiv `1005.5278`, `lmcs:1038`, title regex, and author regex matched **only** `jonsson-nordlander-lmcs2010-supercomp-r14-linearity` (`RESULTS.md`: `False`); `0` duplicate siblings (`lagerkvist-mfcs2016.64-uncountable-r13` is CSP clone theory, unrelated).
- **Web searches (`search_web`, `5` queries):** covered Jonsson–Nordlander `(R13)`/`(R14)` linearity, *Taming code explosion* (*PEPM 2011*), Jonsson 2011 PhD thesis, Bolingbroke–Peyton Jones 2010/2013, Mitchell 2010, Klyuchnikov 2010, Krustev 2012, Mendel-Gleason, and Klimov (`0` prior refutations).

## 3. Full Verified OA PDF Scan Table (Swift `PDFKit`)

Every PDF verified `%PDF-` magic, page-1 identity, and lowercase 64-hex SHA-256 (`9/9` unique non-self SHAs; VoR and `self_1005_5278v2.pdf` are byte-identical, so `10/11` unique SHAs overall):

| File | Class | pp. | PDF bytes | UTF-8 bytes | chars | SHA-256 |
|---|---|---:|---:|---:|---:|---|
| `ax_1512_03859_ln15.pdf` | nonself | 18 | 256,272 | 60,249 | 58,821 | `eac9a39cdce3924908f8069263e89335453f59f43305ef5bc13bfeb8ecf3ffb6` |
| `ax_1607_02230_dc.pdf` | nonself | 23 | 270,936 | 60,236 | 58,093 | `7420a37e2af7be1792f8801c43b3893b677eef2d3638a41d199b00b6c042de7c` |
| `ax_1705_06738_ln17b.pdf` | nonself | 37 | 354,756 | 113,951 | 112,662 | `53137f89d89c612aafd839b1e045cba0d4af6534305c455e637babfd79864e55` |
| `ax_1708_09002_ln17.pdf` | nonself | 21 | 287,361 | 81,632 | 80,837 | `220a250541578c408db013e323aed4cf9692265d4f8f14e2b17cd328dc237053` |
| `ax_2410_02232_cp24.pdf` | nonself | 55 | 1,152,382 | 198,681 | 167,235 | `b64d629d6e2b559b59d30f71176a3a554a6a00599537e9b5170b5243c0952d2f` |
| `clcam_tr835_bolingbroke13.pdf` | nonself | 230 | 1,613,442 | 587,047 | 554,848 | `5ebbaa07952ff55d2257652222dd8cce5ec5f24a31f5f4c958b66562c02dc586` |
| `ndm_mitchell10.pdf` | nonself | 12 | 226,531 | 67,012 | 66,207 | `4f948532a2672dc9d07cbea9d9a4d7f0cd0c4b3f6a0a3d38306d6625617e52da` |
| `s2_10.pdf` | nonself | 12 | 382,365 | 71,050 | 69,155 | `0ade6f4df0e63a5180f64cdabcae70e5e5e066ad270b3f78c56b7a6a5e82bbaf` |
| `zen_23269068_numlang.pdf` | nonself | 376 | 1,743,191 | 475,412 | 471,633 | `79f5db96ba727378a270efa2fd9e3c35afddc0de02e45d5a547dc9e02b72dc9d` |
| `self_1005_5278v2.pdf` | self_dup | 39 | 368,900 | 99,149 | 95,377 | `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934` |
| `vor_lmcs1038.pdf` | vor | 39 | 368,900 | 99,149 | 95,377 | `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934` |

- **Hits summary:** `0` hits on `R13`/`R14`, `0` refutations of dropping `x ∈ linear(f)` from `(R13)`. Bolingbroke 2013 PhD thesis (`clcam_tr835_bolingbroke13.pdf`, `230` pp.) mentions relaxing classical deforestation's linearity restriction via sharing analysis (Chin 1990 / Hamilton 1993), unrelated to JN10 `(R13)`; Chen & Parreaux 2024 (`ax_2410_02232_cp24.pdf`) discusses runtime linearity in deforestation; `zen_23269068_numlang.pdf` (`376` pp.) uses `15.11`/`15.13`/`27.5.11` numbering unrelated to JN10.
- *(Deleted wrong-paper catches: `eptcs_320_9.pdf` [`hep-ph` jet tagging] and `eptcs_341_5.pdf` [`IEEE Sensors` LIDAR SLAM].)*

### Separated Totals (Python-verified, `10/11` unique SHAs)

| Subset | PDFs | pp. | PDF bytes | UTF-8 bytes | chars |
|---|---:|---:|---:|---:|---:|
| Disjoint non-self (`nonself`) | `9` | `784` | `6,287,236` | `1,715,270` | `1,639,491` |
| Self-deposit (`self_dup`: `1005.5278v2`, byte-identical to VoR) | `1` | `39` | `368,900` | `99,149` | `95,377` |
| Published VoR (`vor`: `lmcs1038.pdf`) | `1` | `39` | `368,900` | `99,149` | `95,377` |
| **Total (incl. VoR + self_dup)** | **`11`** | **`862`** | **`7,025,036`** | **`1,913,568`** | **`1,830,245`** |

## 4. Disclosed Residuals

1. `S2_CIT_DOI=404` (`S2_CIT_ARX=200` returned `40/40`, `next: None`); `OpenAlex filter=cites:` skipped (known daily `429`).
2. Jonsson's 2011 PhD thesis (`diva2:997995`) and *PEPM 2011* (`10.1145/1929501.1929507`, `diva2:1013417`) are behind DiVA/closed ACM DL (not bypassed).
3. Keldysh 2018 preprints (`10.20948/prepr-2018-111`, `10.20948/prepr-2018-209`) failed TLS verification (`curl (60)` self-signed cert chain; not bypassed with `-k`).
4. `s2_02` (Bristol *FliPpr* `2018`) returned `HTTP 403`; `s2_07` (Springer *FliPpr* `2013`) returned `HTTP 503`.
5. Closed/unretrieved citers (e.g., *ISIE 2011*, Krustev 2012 Coq, Bolingbroke–Peyton Jones 2010, Klyuchnikov 2009–2012, Reich 2013, Schilling 2013, Dever–Hamilton 2012, Askar–Delaware 2019) checked at title/metadata level only.
6. One `search_web` query (`Mendel-Gleason`/`Klyuchnikov`/...) initially returned an empty summary; rerun succeeded cleanly.

## 5. Hygiene

- `/tmp/jn10_g3` deleted (`SCRATCH_EXISTS=NO`).
- `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and `CONTESTED.md` untouched (`CONTESTED.md` absent).
- Zero commits/pushes; `0` `__pycache__`/`.pyc` created.
