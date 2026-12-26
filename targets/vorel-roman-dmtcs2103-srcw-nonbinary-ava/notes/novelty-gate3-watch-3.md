# Gate 3 Independent Novelty Audit — `vorel-roman-dmtcs2103-srcw-nonbinary-ava`

- **Verdict:** **PASS** (no prior proof, disproof, or classification found for non-binary $|I| \ge 3$ $\mathrm{SRCW}_{I,\{ava\}}$ [$v \notin a^*$], either `general` or `S.C.`)
- **Reviewer:** `watch-3` (independent Gate 3; strictly independent of `scout-4`, `check-2` [G1], `watch-4` [G2], and `audit-4` [P1])
- **Target:** `targets/vorel-roman-dmtcs2103-srcw-nonbinary-ava/` (`PROVED`, `NP`-complete for all $|I| \ge 3$, `general` and `S.C.`)
- **Source:** V. Vorel & A. Roman, *Parameterized Complexity of Synchronization and Road Coloring*, *Discrete Mathematics & Theoretical Computer Science* **17**:1 (2015), pp. 283–306 (§5 p. 303 & Table 3 p. 304; `doi:10.46298/dmtcs.2103`, `dmtcs:2103`, `hal:hal-01196846` v1)
- **Window (UTC):** `2026-12-26T22:12:26Z` – `2026-12-26T22:14:01Z`

## 1. VoR Verification, HAL Version Guard, Visual Check, License & Siblings

- **VoR landing:** `https://dmtcs.episciences.org/2103` — `HTTP 200`, `160,546` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits; exact Episciences license: `https://about.hal.science/hal-authorisation-v1`.
- **VoR PDF:** `https://dmtcs.episciences.org/2103/pdf` — `HTTP 200`, `%PDF-1.5`, **`404,091` B**, **`24` pp.** (strictly matches published `pp. 283–306`; `42,519` UTF-8 B extracted via Swift `PDFKit`).
- **SHA-256:** `bafe30aa2910a1ba12927097e7e70f41bf2b0eb2f7416fd89930a85af8de1902` (exact match to `TARGET.md`).
- **HAL version guard:** `halId_s:hal-01196846` — `HTTP 200`, `numFound=1`, **`version_i=1`**, `page_s="283--305"` (metadata typo vs. 24-page VoR ending on blank-body p. 306), `publicationDate_s="2015-04-22"`, `dmtcs-17-1-18.pdf` (no newer `v2+`).
- **Visual `page_image` check (pp. 1, 21, 22):**
  - p. 1 masthead: *Discrete Mathematics and Theoretical Computer Science*, `DMTCS vol. 17:1, 2015, 283–306` (with journal's own header typo `revised 14th Oct. 1998`).
  - p. 21 (`p. 303`): §5 `SRCW` box definition and surrounding quote verified verbatim.
  - p. 22 (`p. 304`): Table 3 verified visually — for $|I| = 3, 4, \dots$, both `general` and `S.C.` are marked **`?`** across `W = {abb}`, `W = {ava} (v ∉ a*)`, and `other forms of W`.
- **Local siblings & collisions:** `0` sibling duplicates across **`3,350`** `targets/*/TARGET.md` and `RESULTS.md` (`vorel-1412.0799-srcw-sc-t4-npc` is strictly binary $|I|=2$ only; `fpsv-1511.08396`, `olschewski-1004.3246`, `szykula-1407.5068`, `szykula-2608.24245`, `volkov-2508.15655-*` are all distinct). `0` matches across **`303`** `targets/*/CONTESTED.md`.

## 2. Citation Graph Deltas (vs. G2 `watch-4`)

| Source | HTTP | G3 Value | Delta vs. G2 | Notes |
| --- | --- | --- | --- | --- |
| Crossref (`10.46298/dmtcs.2103`) | `200` | `is-referenced-by-count = 3`, `update-to = None`, `updated-by = None` | `0` | Clean |
| OpenCitations v2 | `200` | `3` citing works | `0` | Clean |
| OpenAlex single-work (`W1843530649`) | `200` | `cited_by_count = 12`, `is_retracted = False` | `0` | `updated_date = 2026-12-17T07:06:39.104651` |
| OpenAlex `cites:` | not queried | Skipped | — | Known shared-IP daily `429` exhaustion |
| Semantic Scholar (`DOI`, `limit=100`) | `200` | **`10/10`** (`next = None`) | `0` | Identical set to G2 |
| zbMATH Open (`ZB_KW`) | `404` | Not found by query string | — | G2 verified `Zbl 1326.68178` |

## 3. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `200` | `SRCW`: `0`; `road coloring`: `1` unrelated outclaim (`IIS-C-3634`, Road Coloring Game) |
| `lefttosolve.com` (`/api/problems?q=synchronizing`) | `200` | `0` `srcw`/`vorel`/`road_color` hits |
| `hexagonmath.org` (`6` sitemaps) | `200` (`10,563` URLs) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`554` URLs) | Only `cerny-synchronizing-automata` (Černý bound, unrelated) |
| Zenodo API (`/api/records?q=...`) | `200` | `"constrained synchronization" OR "SRCW"`: `5` civil-eng/bio noise; `"10.46298/dmtcs.2103"`: `0` |
| Figshare API (`POST /v2/articles/search`) | `200` | `0` (`[]`) |
| DataCite API (`page[size]=50`) | `200` | `16` unrelated (wireless/tensor/quantum) |
| HAL API | `200` | `hal_q`: `3` biology/sports noise (`hal-01196846` checked separately above) |
| GitHub Issues Search | `200` | `2` unrelated (`hectormosq/arena#3`, `trureturing-research#271` deletion-minimal reset `FP^NP-c`) |
| arXiv API (`export.arxiv.org`) | `200` | `6/6` Hoffmann constrained-sync papers (`2108.00081` & `2108.06984` scanned in G2; other `4` scanned below) |
| `tools/novelty_grep.py` | local snapshots (`860` files) | `0/860` hits |
| Local catalogs (`palomar_177.xml`, `formal-math-studies-catalog-2026-12-26.json`, `watch/WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`) | local files | `0` hits across all four |

## 4. `search_web` Queries (`8`, all clean)

1. `("Vorel" "Roman" OR "Vorel" "dmtcs.2103" OR "SRCW") ("ava" OR "non-binary" OR "nonbinary" OR "ternary" OR "three-letter" OR "PSPACE")`
2. `("Berlinkov" OR "Kisielewicz" OR "Szykuła" OR "Martyugin" OR "Volkov" OR "Ryzhikov" OR "Hoffmann" OR "Radev") "constrained synchronization" OR "SRCW" OR "regular constraint" "synchronizing"`
3. `"constrained synchronization" "automata" ("non-binary" OR "3-letter" OR "ternary" OR "PSPACE-complete" OR "NP-complete" OR "undecidable" OR "2020"–"2026")`
4. `site:elar.urfu.ru "10995/132393" OR "Volkov" "Synchronization of finite automata" pdf`
5. `"road coloring" ("ava" OR "SRCW" OR "non-binary" OR "ternary") ("NP-complete" OR "NP-hard" OR "polynomial" OR "Table 3") -dmtcs.2103`
6. `"Fernau" "constrained synchronization" "MFCS" "2019" OR "LIPIcs" OR "Stefan Hoffmann" "arXiv" "synchronization" "2022"–"2025"`
7. `"A complete solution to the complexity of Synchronizing Road Coloring for non-binary alphabets" OR ("Roman" "Drewienkowski" "2015")` (confirmed fixed-length `SRCP`, not prescribed-word `SRCW`)
8. `"Roman" "Drewienkowski" ("SRCW" OR "prescribed" OR "ava" OR "abb" OR "word") "road coloring"` (confirmed `SRCP` only)

## 5. Disjoint Full-Text `PDFKit` Scans (`G3-new` = `5` OA PDFs; `0` overlap with G2)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition (G3-new) |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_2005_04042.pdf` | 28 | 387,118 | 68,050 | 66,344 | `16a3580b327dc521` | Hoffmann (2020), constrained sync under regular commutative constraints — distinct |
| `ax_2005_05907.pdf` | 33 | 407,265 | 86,507 | 81,725 | `d70fedee89d74433` | Hoffmann (2020), ideal separation & constrained sync (cites *JCSS* 2019 background only) — distinct |
| `ax_2006_01903.pdf` | 18 | 253,982 | 48,110 | 46,641 | `1ec2f4e11d770d64` | Hoffmann (2020), class of constrained sync problems in `NP` — distinct |
| `ax_2109_02743.pdf` | 20 | 911,422 | 66,550 | 65,014 | `281da40899847bf6` | Hoffmann (2021), constrained sync for commutative automata — distinct |
| `mfcs_2019_63.pdf` | 14 | 582,570 | 49,445 | 47,874 | `d3f5aa737c5347e5` | Fernau–Gusev–Hoffmann–Holzer–Volkov–Wolf (*MFCS* 2019, `LIPIcs.MFCS.2019.63`), 2-state ternary constraint `PSPACE-C` (distinct from `SRCW`) — distinct |
| **`G3-new` subtotal (`5`)** | **`113`** | **`2,542,357`** | **`318,662`** | **`307,598`** | — | **`0` collisions (verified disjoint from G2)** |
| **`G2-only` subtotal (`12`)** | **`351`** | **`5,498,815`** | **`818,945`** | **`789,039`** | — | From `novelty-gate2-watch-4.md` (incl. `vorel_phd_2018.pdf`, `ax_1412_0799.pdf`) |
| **`Combined G2+G3` (`17`)** | **`464`** | **`8,041,172`** | **`1,137,607`** | **`1,096,637`** | — | **Disjoint exact totals verified** |

## 6. Disclosed Residuals & Hygiene

- **Skipped / unavailable:** `OpenAlex cites:` skipped (daily `429`); `zbMATH` `404` (G2 verified `Zbl 1326.68178`); `elar.urfu.ru/handle/10995/132393` returned no static `/bitstream/*.pdf` link in HTML (Volkov 2022 RMS bibliography checked via `rm10005.pdf` in G2).
- **Paywalled / `403` citers (inherited from G2):** `Bruchertseifer & Fernau` (*RAIRO* 2021, `403`), `Fernau–Heggernes–Villanger` (*JCSS* 2015), `Fernau` (*LATA* 2019), `Kelley` (*SIGACT* 2014), `Grech & Kisielewicz` (*DAM* 2020 `10.1016/j.dam.2020.04.029`), `Vorel & Roman` (*JCSS* 104, 2019 — covered by Vorel 2018 PhD §5.3 in G2), `Roman & Drewienkowski` (*Inf. Comput.* 242, 2015 — fixed-length `SRCP`), `Hoffmann` (*TCS*/*COCOON* 2021).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Fresh novelty audit only — does not review mathematical correctness of `PROOF.md` or `verify.py`. Scratch directory `scratch/vr_g3` deleted upon completion.
