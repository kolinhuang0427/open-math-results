# Gate 3 High-Vigilance Novelty & VoR Audit — `anselmo-dmtcs406-reg-subset-ald`

- **Verdict:** **PASS** — `0` prior proofs, disproofs, errata, retractions, or sibling collisions found across `2007–2026` for $\mathrm{REG} \subseteq \mathrm{ALD}$ or arbitrary-alphabet commutative regular languages $\subseteq \mathrm{ALD}$ (Anselmo, Cherubini, & San Pietro, *DMTCS* **9:2** (2007), pp. 153–174, §1 pp. 153–154 & §4 pp. 172–173).
- **Reviewer:** `watch-1` (independent Gate 3; independent of `scout-4`, `audit-1`, `check-1` [G1], `watch-3` [G2 `#5494`], `audit-5` [P1 #1 `#5527`], and `audit-3` [P1 #2 `#5542`])
- **Target:** `targets/anselmo-dmtcs406-reg-subset-ald/` (`doi:10.46298/dmtcs.406`, `hal:hal-00966526` v1, `dmtcs:406`, `Zbl 1152.68455`; `19.5` years since publication `2007-01-01`, `21.5` years since acceptance `2005-07-01`)
- **Window (UTC):** `2026-12-27T01:39:12Z` – `2026-12-27T01:41:50Z`

## 1. VoR Visual Check, HAL, Errata, License & Local Dedup

- **VoR landing (`https://dmtcs.episciences.org/406`):** `HTTP 200`, `160,597` B; errata regex scan (`errat|corrigend|retract|addend|withdraw`) returned `[]`; license **`https://about.hal.science/hal-authorisation-v1`** (matches Crossref; OpenAlex quirk reports `cc-by`).
- **VoR PDF (`https://dmtcs.episciences.org/406/pdf`):** `HTTP 200`, `309,957` B, **`22` pp.** (`pp. 153–174`), SHA-256 `5d8ee9ce677c051856de18c6c038d95959c327c0284fe60f64dc0c8017c0bbb0` (exact match to `TARGET.md`).
- **HAL (`hal-00966526`):** `HTTP 200`, `version_i=1` (no `v2+`), `docType_s="ART"`, `page_s="153--173"` (vs served VoR ending on printed p. `174`), `publicationDateY_i=2007`, `licence_s="https://about.hal.science/hal-authorisation-v1/"`, `files_s=["https://inria.hal.science/hal-00966526/file/663-2380-1-PB.pdf"]` (fetched & tracked separately below: `23` pp. / `391,600` B, SHA `c957177f434d9873f3a1c58865f48855ff47e5864af10556030aec25c5163f0f`).
- **Visual `page_image` verification (`high`):**
  - **PDF p. 1:** `DMTCS vol. 9:2, 2007, 153–174`, `received 15 Jan 2005, revised 10 Jun 2005, accepted 1 Jul 2005`, footer `1365–8050 © 2007 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`, Abstract verbatim: *"For instance, it is unknown, at the present, whether the ALD family includes the regular languages."*
  - **PDF p. 2 (printed p. 154):** §1 verbatim matches `TARGET.md` (*"The main open problem about the ALD family is the inclusion of regular languages in the ALD family. ... These considerations, together with many efforts towards finding a negative answer to the question, seem to support the conjecture that every regular language is ALD. Unfortunately, the proof techniques applied to show that each of these families are ALD do not seem to be generalizable to every regular language."*).
  - **PDF pp. 20–21 (printed pp. 172–173):** §4 *Conclusions* (*"and that may be all regular languages are indeed ALD"*) + Acknowledgements (`Bertsch`, `Nederhof`, `Volkov`).
- **Local deduplication:** `targets=3,418` (`sibs=['anselmo-dmtcs406-reg-subset-ald']`), `CONTESTED.md`: `[]`, `RESULTS.md`: `0` hits.

## 2. Citation APIs, Companion Papers & Deltas vs Gate 2 (`2026-12-27T00:59Z`)

| Source | Target | HTTP | G3 Result | Δ vs G2 |
| --- | --- | :---: | --- | :---: |
| Crossref | `10.46298/dmtcs.406` | `200` | `refby=1`, `upd_to=None`, `upd_by=None`, issued `2007-01-01`, license `hal-authorisation-v1` | `0` (`1 → 1`) |
| OpenAlex single-work | `W1495688686` | `200` | `cb=1`, `retr=False`, `oa=diamond`, `cby=[2024:1]` | `0` (`1 → 1`) |
| OpenAlex `filter=cites:` | — | skipped | Shared-IP daily `429` exhaustion | — |
| OpenCitations v2 | `doi:10.46298/dmtcs.406` | `200` | `1` row (`2024-01-31`, `10.54919/physics/55.2024.30lw7`) | `0` (`1 → 1`) |
| Semantic Scholar `/citations` | `DOI:10.46298/dmtcs.406` | `200` | `1/1` (`next=None`; unrelated 2024 linguistics paper) | `0` (`1 → 1`) |
| Semantic Scholar `/paper/search` | phrase query | **`429`** | Stopped immediately (no retries) | still `429` |
| Companion `TCS 2002` (`10.1016/s0304-3975(00)00417-5`) | `CR`/`OA`/`OCv2`/`S2` | `200` | `CR=2`, `OA=4` (`W2057762628`, `cby=[]`), `OCv2=3` (`DLT 2001`, `dmtcs.406`, `Comp. Lang. 2000`), `S2=0/0` | `0` |
| Companion `DLT 2001` (`10.1007/3-540-45446-2_11`) | `S2` | `200` | `S2=1/1` (`dmtcs.406` itself) | `0` |
| zbMATH Open `ZB_TI` & **`ZB_ALD`** | title & phrase | **`200`** | **`Zbl 1152.68455`** (`errata=None`); **`ZB_ALD=5`** (`1102.68490`, `0960.68084`, `1042.68608`, `0988.68100`, `1152.68455`) — **0 post-2007 papers**! | **closed G2 `ZB_ALD` timeout** |

*(Note: `Zbl 0988.68100` linked `www.openaccessrepository.it/record/180990` for `TCS 2002`, which returned `HTTP 404`.)*

## 3. Mandatory Registries (`12/12` checked) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | local index | `dmtcs.406`, `hal-00966526`, `stencil tree`: `{}`; `associative language description`: `1 open` (`IIS-O-6020`, unrelated) |
| `lefttosolve.com` (`/api/problems?q=`) | `200` | `associative+language`: `5` unrelated MO items; `stencil+tree`: `919` broad noise (`0` ALD/Anselmo/stencil hits) |
| `hexagonmath.org` live sitemaps (`10,731` URLs) + snap `0116` (`285,501` B) | `200` | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `2` unrelated (`arxiv-1506-04406-smith-conjecture-35` substring `406`) |
| HAL (`/search/`) | `200` | `numFound=1` (`hal-00966526` self only) |
| Zenodo (`/api/records`) | `200` | `total=0` |
| Figshare (`POST /v2/articles/search`) | `200` | `count=0` |
| DataCite (`/dois?...&state=findable,registered,draft`) | `200` | `10.46298/dmtcs.406`: `0`; `"associative language description"`: `0` |
| GitHub Search (`repositories` & `issues`) | `200` | `repos=0`; `issues=7` unrelated noise items |
| **`arXiv` API (`export.arxiv.org`)** | **`200`** | **Closed G2 `arXiv` API `429`!** `"associative language description(s)"`: `2` unrelated (`2103.14785v3`, `2310.06992v2`); `"stencil tree(s)"`: `0`; `"restarting automata"`: `4` (`2309.02759`, `1708.06470`, `1511.08642`, `1101.1640`, all scanned below) |
| `tools/novelty_grep.py` | `878` files | `0` hits |
| Local catalogs (`palomar_182.xml`, `WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`, `solved-conjectures/{CONTENTS,HISTORY}.md`) | local files | `0` hits across all five (`FMS*.json` absent locally) |

## 4. Targeted `search_web` Queries (`9` returned; `1` empty)

1. `"associative language description" OR "associative language descriptions" ("regular languages" OR "REG" OR "commutative" OR "open problem" OR "inclusion") 2007..2026` — `dmtcs.406` only.
2. `("Anselmo" OR "Cherubini" OR "San Pietro" OR "Crespi Reghizzi" OR "Madonia" OR "Giammarresi" OR "Mandrioli" OR "Pradella" OR "Lonati" OR "Breveglieri") ("associative language" OR "ALD" OR "stencil tree") ("regular" OR "commutative" OR "conjunction") 2007..2026` — `dmtcs.406` & `TCS 2002` only.
3. `("Castiglione" OR "Malcher" OR "Okhotin" OR "Pighizzini" OR "Cerno" OR "Černo" OR "Mráz" OR "Polák" OR "Klíma" OR "Pin" OR "Sakarovitch" OR "Almeida" OR "Volkov") ("associative language" OR "ALD" OR "stencil tree" OR "regular languages and associative")` — `dmtcs.406` & Černo–Mráz only.
4. `"Regular languages and associative language descriptions" OR "dmtcs.406" OR "hal-00966526"` — `dmtcs.406` / HAL only.
5. `"associative language" "regular" ... filetype:pdf` — generic automata handouts only.
6. `"associative language description" ("2015" .. "2026")` — no post-2007 resolution surfaced.
7. `"10.1016/j.ic.2011.07.001" OR "10.1016/j.tcs.2006.01.038" "associative language" OR "stencil" OR "ALD"` — picture grammars, unrelated to $\mathrm{REG} \subseteq \mathrm{ALD}$.
8. `"Clearing restarting automata" "ALD" OR "associative" filetype:pdf` — surfaced Černo (2010) thesis (`cuni_34195_dptx.pdf`, scanned below) & Černo–Mráz (*ICGI 2012*, `pmlr_cerno12a.pdf`, scanned below).
9. `site:dspace.cuni.cz "Clearing Restarting Automata" "Černo" OR "Cerno" pdf` / `"dspace.cuni.cz" "Černo"` — confirmed handle `20.500.11956/34195` (`2010-09-13`).

## 5. Full-Text `PDFKit` Scans — `6` G3-New Non-Self + `1` HAL Self-Deposit

All `7` files verified `%PDF-`, extracted via `PDFKit` (`extract_bin`; `has_p1=True` on all `7`), strict `64`-hex lowercase SHA-256 verified programmatically, pairwise unique, and disjoint from VoR (`5d8ee9ce677c051856de18c6c038d95959c327c0284fe60f64dc0c8017c0bbb0`) and all `3` G2 PDFs (`80` pp.). *(Discarded unrelated `cuni_cerno_thesis.pdf` from handle `37400` before tabulation — Czech bachelor's thesis unrelated to automata.)*

### Non-Self G3-New OA PDFs (`6` PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `arx_1101_1640.pdf` | 14 | 205,916 | 43,604 | 42,088 | `24ef66cbe727e60f9024daa36bd7ef5ee37c87f6259a1d0ef084ab30c5a2da46` |
| `arx_1511_08642.pdf` | 11 | 181,522 | 20,312 | 19,379 | `cf795df36fc4ad0902834a3ee9328cf890dc7d326702b0bb5fcd91b480428705` |
| `arx_1708_06470.pdf` | 15 | 191,053 | 56,237 | 55,264 | `178ccda3215b27abead562a6c27d1019f748c666d00d3f72eed6a4ba30eb3534` |
| `arx_2309_02759.pdf` | 15 | 252,347 | 53,867 | 53,144 | `4173b538e56f12041128d10f25da32fdec1d9b92dee15cc3d8a8579fa463efda` |
| `cuni_34195_dptx.pdf` | 118 | 1,002,646 | 205,018 | 197,026 | `eefbf1f535e1e744257044bfc5a337f950e80bde22d628f34facc1fb756499a2` |
| `pmlr_cerno12a.pdf` | 15 | 306,121 | 48,161 | 46,703 | `4dff085b75bfe31c553dc0b145d911805ab1113ada888076ca70eb2e23522a8b` |

### HAL Self-Deposit (`1` PDF, tracked separately)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| --- | ---: | ---: | ---: | ---: | --- |
| `hal_663.pdf` | 23 | 391,600 | 69,605 | 65,963 | `c957177f434d9873f3a1c58865f48855ff47e5864af10556030aec25c5163f0f` |

| Cohort | PDFs | Pages | PDF Bytes | UTF-8 Bytes | Chars |
| --- | ---: | ---: | ---: | ---: | ---: |
| G3-new (non-self) | `6` | `188` | `2,139,605` | `427,199` | `413,604` |
| G2-only (excl. HAL) | `3` | `80` | `952,843` | `149,191` | `144,505` |
| **Combined disjoint (excl. HAL self-deposit)** | **`9`** | **`268`** | **`3,092,448`** | **`576,390`** | **`558,109`** |
| **Combined disjoint (incl. `hal_663.pdf`)** | **`10`** | **`291`** | **`3,484,048`** | **`645,995`** | **`624,072`** |

*(Scan findings: `cuni_34195_dptx.pdf` — Peter Černo's 2010 Charles University Master's thesis, §2.4 pp. 32–34, `62` hits — summarizes ALD from Cherubini et al. [2002] and explicitly states **"It is not known whether all regular languages are ALD"** / **"whether the ALD family includes the regular languages"**; `0` resolving hits across all `6` non-self PDFs.)*

## 6. Disclosed Residuals & Hygiene

- **Rate limits / missing / non-OA:** `S2 /paper/search` `HTTP 429` (stopped immediately); `OpenAlex filter=cites:` skipped (daily `429`); `www.openaccessrepository.it/record/180990` (`TCS 2002` OA link from `Zbl 0988.68100`) returned `HTTP 404`; `ARX_CR`/`ARX_LT` saw one transient local `Errno 61` (`ARX_Q1`/`ARX_Q2`/`ARX_RA` and `HX_LIVE` succeeded `200`); `FMS*.json` absent locally; paywalled companions `TCS 2002`, `DLT 2001`, `Comp. Lang. 2000`, `Inf. Comput. 2011`, `TCS 2006`; `DBLP`/`ECCC`/`hal.science` UI/`MathSciNet`/`Google Scholar` not directly queried.
- **Hygiene:** `TARGET.md`, `PROOF.md`, `AUDIT.md`, `verify.py`, and other `notes/` untouched; `0` commits/pushes; `0` `__pycache__`; `/tmp/ans07_g3` deleted after programmatic 64-hex SHA verification.
- **Scope:** Fresh-date novelty & VoR audit only — does not review proof correctness (`audit-5` / `audit-3`).
