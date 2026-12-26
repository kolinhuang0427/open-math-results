# Gate 3 Independent Novelty & VoR Check — `figueira-jair4658-vertical-xpath-conj43`

- **Verdict:** **PASS** (`0` prior proofs, disproofs, resolutions, errata, or sibling collisions found for Conjecture 43)
- **Reviewer:** `watch-2` (independent of `scout-3`, `check-1` [G1], `watch-3` [G2], and `audit-5` [P1/P2])
- **Target:** `targets/figueira-jair4658-vertical-xpath-conj43/` (`PROVED`, *JAIR* **53** (2015), pp. 271–314, §5 Conjecture 43 p. 310 / PDF p. 40; `doi:10.1613/jair.4658`, `jair:10945/26076`)
- **Window (UTC):** `2026-12-26T22:38:57Z` – `2026-12-26T22:42:49Z` *(post-write verification logged below)*
- **Prior G2 baseline:** `notes/novelty-gate2-watch-3.md` (`2026-12-26T21:05:10Z` – `21:08:12Z`, `PASS`, `16` non-VoR OA PDFs = `466` pp. / `17,679,543` pdf B / `1,528,786` UTF-8 B / `1,416,210` chars)

## 1. VoR Verification, Errata, License, Siblings & `CONTESTED.md`

- **VoR landing (`https://jair.org/index.php/jair/article/view/10945`):** `HTTP 200`, `22,247` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`/`expression of concern`.
- **VoR PDF (`https://jair.org/index.php/jair/article/download/10945/26076`):** `HTTP 200`, `%PDF-1.5`, **`1,450,807` B**, **`44` pp.** (strictly matches published `pp. 271–314`; `115,015` UTF-8 B / `104,368` chars extracted via Swift `PDFKit`).
- **VoR SHA-256:** `48ae09463c1658e65318168cd86088cd69a5b1d80f5870b3731e0a2a144ecb3e` (exact match to `TARGET.md:16`).
- **Verbatim Conjecture 43 (`vor.pdf` p. 40 / paper p. 310):** `Conjecture 43. ≡↓↑_{r,s,k} ⊋ ≡↓↑_{r′,s′,k′} for all (r,s,k) < (r′,s′,k′), r + s ≥ 2.` (Note: `PDFKit` drops the non-equality glyph `⊋`, already visually verified in G2.)
- **License note:** `vor.pdf` p. 1 carries `©2015 AI Access Foundation. All rights reserved.` and the landing page footer carries `© Copyright 1993-2025 AI Access Foundation, Inc.` (matches `TARGET.md:19`: `Copyright © 2015 AI Access Foundation. All rights reserved. (Open Access VoR)`). Minor metadata discrepancy: `OpenAlex` lists `'cc-by'` on the JAIR PDF URL, while `Crossref` has `license=None`.
- **Preliminary & follow-up versions:**
  - Preliminary conference version: *Basic Model Theory of XPath on Data Trees*, **ICDT 2014** (`openproceedings.org/2014/conf/icdt/FigueiraFA14.pdf`, `hal-01793608 v1`, `11` pp., scanned below). Contains only the data-free downward XPath hierarchy conjecture, **not** Conjecture 43.
  - Follow-up journal article: *Model Theory of XPath on Data Trees. Part II: Binary bisimulation and definability*, *Inf. Comput.* **255** (2017): 195–223 (`doi:10.1016/j.ic.2017.01.002`, `Zbl 1372.68078`, `CR upd=None`, `OA retr=False`).
  - Newly surfaced related journal paper: Abriola–Figueira–González, *Axiomatization of XPath with general data comparison*, *J. Appl. Non-Class. Log.* **35**(3):317–336 (published online `2024-11-25`, `doi:10.1080/11663081.2024.2430110`; Hilbert-style axiomatizations for `CoreDataXPath(↓)` — unrelated to Conjecture 43; its 2 citers `2607.20183` and `2505.17240` were already scanned in G2).
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:**
  - `targets/*/TARGET.md` (`3,352` siblings scanned): `0` duplicates (`barany-fsttcs2012.99`, `barcelo-1507.07911`, `bienvenu-1103.1529`, `figueira-1202.3957`, `hofman-1208.2751`, `wu-1402.6067` are distinct; `delavina-wowii-conj434c` matched `conjecture 43` as a prefix of `434c`; remaining `nesting depth` matches are unrelated papers).
  - `RESULTS.md`: `0` duplicates (`barany-fsttcs2012.99` L16678 and `figueira-1202.3957` L17445 are distinct).
  - `targets/*/CONTESTED.md` (`303` scanned): `0` target collisions (`ghr95-b94-maximal-path` matched unrelated text).

## 2. Fresh Citation APIs & Deltas vs. G2 (`21:05Z` -> `22:39Z`)

| Source | Target | HTTP | G2 | G3 | Delta / Notes |
| --- | --- | :---: | :---: | :---: | --- |
| Crossref | `10.1613/jair.4658` | `200` | `refby=12` | `refby=12` | **`+0`**, `upd_to=None`, `upd_by=None` |
| OpenAlex single-work | `W2213813753` | `200` | `cb=30` | `cb=30` | **`+0`**, `retr=False`, `upd=2026-12-23T07:11:59.697180` |
| OpenAlex `cites:` | — | skipped | skipped | skipped | Known shared-IP daily `429` exhaustion |
| OpenCitations v2 | `10.1613/jair.4658` | `200` | `11` | `11` | **`+0`**, latest `2025-10-02` (`10.4204/eptcs.430.2`) |
| Semantic Scholar DOI | `10.1613/jair.4658` | `200` | `23/23` | `23/23` | **`+0`**, all 23 rows checked |
| Crossref | Part II `10.1016/j.ic.2017.01.002` | `200` | (not polled) | `refby=10` | `upd_to=None`, `upd_by=None` |
| OpenAlex single-work | Part II `W2571828207` | `200` | (not polled) | `cb=25` | `bronze` OA (SD `403`), `retr=False`, `upd=2026-12-23T07:11:59.697180` |
| OpenCitations v2 | Part II `10.1016/j.ic.2017.01.002` | `200` | (not polled) | `12` | Latest `2025-10-05` (`10.3390/sym17101659`, scanned below) |
| Semantic Scholar DOI | Part II `10.1016/j.ic.2017.01.002` | `200` | (not polled) | `25/25` | All 25 rows checked; new OA PDFs scanned below |
| Crossref / OA / OCv2 / S2 | *JANCL* `10.1080/11663081.2024.2430110` | `200` | (new) | `0 / 2 / 0 / 2` | `closed`, `retr=False`, `upd=None`; both citers (`2607.20183`, `2505.17240`) scanned in G2 |
| Crossref / OA | *WoLLIC 2021* `10.1007/978-3-030-88853-4_20` | `200` | (not polled) | `refby=0 / cb=0` | `closed` |
| S2 | `10.1093/logcom/exae082` | `200` | (new) | `cc=1` | Sole citer `2607.20183` scanned in G2 |
| zbMATH Open (`curl -g`) | `Model Theory of XPath on Data Trees` | `200` | `1336.68057` | `14` rows | `Zbl 1336.68057` (`errata=None`), Part II `Zbl 1372.68078` (`errata=None`), `Zbl 1540.68069` (*WoLLIC 2021*), `0` errata |
| zbMATH Open (DOI) | `10.1613/jair.4658` | `500` | `400` | `500` | Proxy error; resolved by title search above |

## 3. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `xpath`: `0`; `jair.4658`: `0`; `figueira`: `1` own outclaim (`IIS-C-6594`, `barany-fsttcs2012.99`); `vertical depth`: `2 open / 1 receipt / 22 report` (top hit `IIS-O-1190` Perfect Matching NC); `nesting depth`: `1 open / 2 outclaim / 3 report` (top hit `IIS-C-3723` Dyck factors) |
| `lefttosolve.com` | `200` | `?q=xpath`: `0` items; `?q=vertical+depth`: `30` unrelated (top: generalized star height problem) |
| `hexagonmath.org` (live `6` sitemaps + snap `2216`) | `200` (`10,577` live URLs; `153,237` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`556` URLs) | `0` hits |
| Zenodo (`/api/records`) | `200` | `"10.1613/jair.4658"`: `0`; `"Conjecture 43" xpath`: `154` (top 10 XPath injection/software noise); `"vertical depth" "nesting depth" xpath`: `259` (top 10 XPath injection/dung beetle noise) |
| Figshare (`POST /v2/articles/search`) | `200` | `xpath bisimulation`: `0`; compound query: `20` unrelated (2026-12-26 recent uploads, top 10 inspected) |
| DataCite (`/dois`) | `200` | `xpath "data trees" (...)`: `0`; `"10.1613/jair.4658"`: `1/1` (`10.4230/lipics.csl.2016.32`, scanned in G2) |
| HAL (`/search/`) | `200` | `HAL_xpath`: `10/10` (known + `tel-02276423` 2019 thesis); `HAL_fig`: `18/18` known; `Generalized Keisler Theorems`: `2/2` (`hal-03884240`, `hal-03884245`); `Characterizations for XPath`: `0` |
| GitHub Issues Search | `200` | `"jair.4658"`: `0`; `"10.1613/jair.4658"`: `0`; `"Model Theory of XPath"`: `0`; `"vertical xpath"`: `333` software/UI noise |
| arXiv API (`export.arxiv.org`) | `200` | `ARX_xpath`: `6` (all known: `2406.12090v4`, `1710.08748v2`, `1605.04271v2`, `1202.3957v2`, `1201.0597v2`, `0805.0330v4`); `ARX_conj`: `1` (`1112.0857v1` unrelated); `ARX_gr`: `2607.20183v1`, `2307.09679v2` |
| `tools/novelty_grep.py` | local snapshots | `0` target hits (`claims.md` hits are own `figueira-1202.3957` and `barany-fsttcs2012.99`; `cslib_atom` hits are substring `4658` in commit SHA) |
| Local catalogs (`palomar_179.xml`, `FMS`, `WATCHLIST.md`) | local files | `0` target hits (`WATCHLIST.md` `2` hits are `Conjecture 434e`) |

## 4. Fresh `search_web` Queries (`19/19` returned)

1. `"Conjecture 43" ("XPath" OR "Figueira" OR "Areces" OR "vertical depth" OR "nesting depth")` — clean
2. `"Model Theory of XPath on Data Trees" "Part II" ("hierarchy" OR "nesting depth" OR "vertical depth" OR "strict" OR "conjecture")` — clean
3. `("vertical XPath" OR "XPath on data trees") ("nesting depth" OR "vertical depth" OR "strict hierarchy" OR "proper hierarchy" OR "collapse") 2015..2026` — clean
4. `("Figueira" OR "Abriola" OR "Areces" OR "Fervari" OR "Descotte" OR "Bustos") "XPath" ("hierarchy" OR "depth" OR "bisimulation") 2017..2026` — clean
5. `("Bojanczyk" OR "Libkin" OR "Segoufin" OR "Schwentick" OR "Muscholl" OR "Czerwinski" OR "Hofman" OR "Martens") "vertical XPath" OR ("XPath" "data trees" "hierarchy")` — clean
6. `("Arenas" OR "Barcelo" OR "ten Cate" OR "David" OR "Benedikt" OR "Fan") "XPath" "data trees" ("vertical depth" OR "nesting depth" OR "bisimulation" OR "hierarchy")` — clean
7. `"Abriola" "Descotte" "Figueira" "Model Theory of XPath" "strict" OR "hierarchy" OR "open problem" OR "conjecture"` — clean
8. `"Figueira" "Areces" "10.1613/jair.4658" OR "jair.4658" OR "Model Theory of XPath on Data Trees. Part I"` — clean
9. `"Sergio Abriola" OR "María Emilia Descotte" OR "Raúl Fervari" thesis "XPath" "data trees" ("hierarchy" OR "vertical" OR "nesting depth")` — clean
10. `"Generalized Keisler Theorems" "XPath" OR "jair.4658" OR "Figueira"` — Guillaume Aucher abstract model theory reports (`hal-03884240`/`03884245`), unrelated to Conjecture 43
11. `"Characterizations for XPath" "downward" OR "vertical" "data trees" "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026"` — clean
12. `"Generalized Keisler Theorems for Atomic and Molecular Logics" OR "Generalized Keisler Theorems for First-order Logic and Protologics" Aucher` — unrelated transfer theorems
13. `"Characterizations for XPath" "10.1007/978-3-030-88853-4_20" OR "Areces" OR "Fervari" OR "Figueira"` — *WoLLIC 2021*, González–Abriola, distinct fragment
14. `"Modal logic with relations over paths" "exae082" OR "2307.09679" "hierarchy" OR "nesting depth" OR "vertical depth" OR "Conjecture 43"` — clean
15. `"10.1007/s11225-021-09975-w" OR "10.1007/978-3-319-65340-2_50" OR "10.1007/978-3-319-48758-8_3" "Conjecture 43" OR "vertical depth" OR "nesting depth"` — clean
16. `"Basic Model Theory of XPath on Data Trees" site:openproceedings.org OR "LIPIcs" OR "ICDT 2014" pdf` — located `openproceedings.org/2014/conf/icdt/FigueiraFA14.pdf` (scanned below)
17. `"Nicolás González" "Sergio Abriola" "Characterizations for XPath" pdf OR arxiv OR uba.ar OR conicet` — surfaced UBA thesis + *JANCL* 2025 (`10.1080/11663081.2024.2430110`)
18. `"Axiomatization of XPath with general data comparison" Abriola Figueira Gonzalez` — Hilbert-style axiomatizations for `CoreDataXPath(↓)`
19. `"Abriola" "Figueira" "González" "XPath" (2022 OR 2023 OR 2024 OR 2025 OR 2026) ("hierarchy" OR "vertical" OR "nesting depth" OR "Conjecture 43" OR "strict")` — clean

## 5. Strictly New Non-VoR OA PDFs `PDFKit`-Scanned (`4` PDFs, `0` SHA Overlap with G2 or VoR)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `arx_2208_11354.pdf` | 13 | 250,930 | 46,299 | 44,128 | `f24692ea9a85f852fd3f59092714cfb385bd94a8c607a75f327ee7d7b0645430` | de Groot (`2023`, `exad003` preprint), cites Part II in refs only (`1` `xpath` hit) — unrelated |
| `arx_2307_09679.pdf` | 62 | 1,653,704 | 186,525 | 180,453 | `09ea2e4a37f7693e91f33334c9368629da3fd2f6214045a1ee03aab6349224c8` | Figueira–Goren-Roig (`2024`, `exae082` preprint), PPML/comonadic semantics (`28` `xpath` hits, `0` `4658`/`nesting`/`vertical`/`conjecture`) — distinct |
| `icdt14_openproc.pdf` | 11 | 3,165,365 | 55,810 | 51,141 | `360c3aee5dd6abb7e6a816506d597c8cdee6365ac1aa1bea02ea67d747de46bf` | Figueira–Figueira–Areces (ICDT 2014 prelim. version): `1` `conjecture` hit (data-free downward XPath only, no Conjecture 43) |
| `sym_17_10_1659.pdf` | 16 | 1,942,515 | 47,821 | 46,066 | `02b95ceebacc3a7f44fe1b0f234e4b7fce9cc5ce0250863d9aee77cfa53af0a2` | Liao et al. (*Symmetry* 2025, gold OA), cites Part II in refs only (`1` `xpath` hit) — unrelated |
| **G3-only total (`4` PDFs)** | **`102`** | **`7,012,514`** | **`336,455`** | **`321,788`** | — | **`0` resolving hits (`0` overlap with G2/VoR)** |
| G2 total (`16` PDFs) | `466` | `17,679,543` | `1,528,786` | `1,416,210` | — | From `novelty-gate2-watch-3.md` (sums asserted in Python) |
| **Combined G2+G3 (`20` PDFs)** | **`568`** | **`24,692,057`** | **`1,865,241`** | **`1,737,998`** | — | **Strictly disjoint non-VoR OA corpus** |

## 6. Disclosed Residuals & Hygiene

- **Skipped / server blocks (never bypassed):** `OpenAlex cites:` daily `429` skipped; `zbMATH` DOI query `HTTP 500` (closed by title query `200`, `Zbl 1336.68057`); `hal.science` / `inria.hal.science` / `theses.hal.science` `/document` endpoints returned `12,537`–`12,538` B HTML challenge shells (`hal-01778416`, `hal-01793608` [closed via `icdt14_openproc.pdf`], `tel-02276423`, `hal-03884240`, `hal-03884245`); `Springer` `10.1007/978-3-030-71995-1_28.pdf` `HTTP 503` and `EuropePMC PMC7984107` `HTTP 403`; `ScienceDirect` Part II (`S0890540117300032/pdf`) and ENTCS 2016 (`S1571066116300998/pdf`) `HTTP 403`; `openproceedings.org/2014/conf/icdt/` index `403` (direct paper PDF URL returned `200`).
- **Paywalled / preprint-only gaps:** `exae082` published *JLC* VoR (preprint `2307.09679v2` scanned; published VoR likely added the Part I ref listed by `OCv2`), *JANCL* 2025 (`10.1080/11663081.2024.2430110`, closed), *WoLLIC 2021* (`10.1007/978-3-030-88853-4_20`, closed), plus paywalled citers already disclosed in G2 (`10.1016/j.ic.2017.01.002`, `10.1007/s11225-021-09975-w`, `10.1007/978-3-319-65340-2_50`, `10.1007/978-3-319-48758-8_3`, `10.1007/978-3-662-44145-9_2`, `hdl.handle.net/11086/11913`, UBA thesis of N. González).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), MathSciNet, Google Scholar. `Zenodo` query tails (`10/154`, `10/259` inspected) and `Figshare` (`10/20` inspected) were noisy software/unrelated deposits.
- **Unmodified:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/fig_g3` deleted after verification.
- **Scope:** Novelty and VoR verification only — does not alter or re-audit the mathematical proofs in `PROOF.md`/`verify.py`.
