# Gate 3 Final Independent Pre-Publication Novelty Audit — `lonati-dmtcs511-dwa-scanning-relations`

- **Auditor:** `watch-1` (independent of G2 `watch-4` `#4362`, G1 `check-1`, P1/P2 `audit-2` `#4435`/`#4467`, and owner `scout-4`)
- **UTC window:** `2026-12-26T12:09:06Z` – `2026-12-26T12:10:45Z` (initial check `2026-12-26T12:08:47Z`)
- **Target:** Violetta Lonati and Matteo Pradella, *"Deterministic recognizability of picture languages with Wang automata"*, *Discrete Mathematics & Theoretical Computer Science* **12:4** (2010), pp. 73–94, §6 p. 92 (**16y**, `doi:10.46298/dmtcs.511`, `dmtcs:511`, `hal-00990448`, `Zbl 1286.68291`; *RAIRO-ITA* **45:1**, 2011, pp. 163–180 follow-up `10.1051/ita/2011016`, `Zbl 1219.68100`).
- **Verdict:** **`PASS`** (0 prior resolutions of Open Problem #2 found, 0 errata, 0 workspace siblings, 0 `CONTESTED.md`). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` untouched.

## 1. Canonical VoR, Errata & Workspace Checks

- **DMTCS landing (`https://dmtcs.episciences.org/511`):** `HTTP 200` (`155,977` B), `errata_words=[]` (`0` errata/corrigenda/retractions/addenda).
- **DMTCS VoR PDF (`dmtcs511.pdf`):** `HTTP 200`, **`22` pp.**, **`225,666` B**, **`59,691` UTF-8 B**, **`56,986` chars** (Swift `PDFKit`), SHA-256 **`7929aa98747b6afb3bc55e97ba5c3c4faa0228c2375c5d79fe86e8c53040b365`** (exact match to `TARGET.md`).
- **Visual inspection (`read_file` `page_image`, `medium`):**
  - PDF p. 1: *DMTCS* **12:4**, 2010, 73–94 (received 30 Nov 2009; revised 29 Jul 2010; accepted 5 Oct 2010).
  - PDF p. 9 (journal p. 81): **Figure 3(a–f)** (`(a) S`, `(b) L`, `(c) U`, `(d) C`).
  - PDF p. 20 (journal p. 92): §6 bullet 2 verbatim matching `TARGET.md`.
- **Workspace dedup (`pathlib.glob` over `3,281` `targets/*/TARGET.md` and `300` `CONTESTED.md`):** `SELF_CONTESTED=False`; `1` unrelated `Pradella` hit (`alur-lmcs2008-caret-fo-completeness`). **`0` siblings / duplicates.**

## 2. Mandatory Registries (`12/12`), Snapshots & Citation APIs

- **`tools/novelty_grep.py --regex`:** `rc=0`, `0` matches.
- **`tools/isitsolved_watch.py query --no-fail` (live):** `5/5` queries (`Lonati`, `Pradella`, `Wang automata`, `scanning strategy`, `dmtcs.511`) all `{}` (`0` hits).
- **`palomar_168.xml`, `formal-math-studies-catalog-2026-12-26.json` (`148`), `watch/WATCHLIST.md` (`1,380,331` B):** `0/0/0`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `548` URLs):** `0` hits.
- **`zbMATH Open API` (`curl -g` — closed G2 `zb_511` timeout!):**
  - `an:1286.68291`: `HTTP 200`, `hits=1` (self, `0` errata).
  - `an:1219.68100`: `HTTP 200`, `hits=1` (*RAIRO* 2011, `0` errata).
  - `"Wang automata" "scanning"`: `HTTP 200`, `hits=5` (*RAIRO* 2011, *DMTCS* 2010, *SOFSEM* 2010, *Hypergraph automata* 2013 & 2014).
  - `di:10.46298/dmtcs.511` and `"J-DREC" OR "U-DREC" OR "L-DWA"`: `HTTP 404` (`0` hits).
- **CrossRef:** `HTTP 429` on first call (`cr_511`) — stopped immediately without retrying (G2 `watch-4` had `CR 200`: `dmtcs.511=0`, `ita/2011016=6`, `update-to=None`).
- **OpenCitations v2 + Meta v1 (`HTTP 200`):**
  - `10.46298/dmtcs.511`: `0`.
  - `10.1051/ita/2011016` (*RAIRO* 2011): `7/7` resolved (`LNCS 10703` 2017, *TCS* 2019 full sets of pictures, *Hypergraph Automata* 2013/2014, *2D Rational Automata* 2013, *TCS* 2021 2D pattern matching, *JCSS* 2018 simple picture processing).
  - `10.1007/978-3-642-22256-6_21` (*CIAA* 2011): `2/2` resolved (*Deterministic Sgraffito Automata* 2013, *Restarting Tiling Automata* 2012).
- **Semantic Scholar (`HTTP 200` on BOTH!):**
  - `DOI:10.46298/dmtcs.511`: `cc=10` (unchanged from G2's `10/10` triage!).
  - **`DOI:10.1007/978-3-642-22256-6_21` (*CIAA* 2011 — new hop-2 check!):** `4/4` citers (*2D Limited Context Restarting Automata* 2016, *New Results on Deterministic Sgraffito Automata* 2013, *Restarting Tiling Automata* 2012, *New Models for Recognition of Picture Languages: Sgraffito* 2012 — none compares `S, L/J, U, C`).
- **DataCite (`state=findable,registered,draft`, `HTTP 200`):** `dc_511=0`, `dc_wang=1` (`1302.2840`, scanned in G2), `dc_rairo=0`.
- **HAL (`HTTP 200`):** `hal_1=1` (self), `hal_2=1` (self), **`hal_3=2`** (`inria-00527077/file/RR-7425.pdf` downloaded & `PDFKit`-scanned below + `642531` no file), `hal_4=0`.
- **Zenodo (`HTTP 200`):** `zn_1=0`, `zn_2=14` (unrelated Safe Water Drinking Act / Oxycarenus noise).
- **Figshare (`POST`, `HTTP 200`):** `2/2` both `count=0`.
- **HexagonMath (`HTTP 200` — closed G2 bare-`urllib` `403` skip!):** `4/4` queries all **`count=0`**.
- **LeftToSolve (`HTTP 200`):** `Lonati=0`, `Wang automata=100` (generic `automata` noise), `picture language=2` (unrelated).
- **arXiv API (`HTTP 200`):** `ax_1=1` (`1302.2840v1`, scanned in G2), `ax_2=0`, `ax_3=0`.
- **GitHub Issues (`HTTP 200`):** `gh_1=3` (unrelated), `gh_2=0`, `gh_3=18` (unrelated APFS filesystem issues).
- **Web searches (`search_web`, `6` queries):** checked *CIAA 2011* (*Towards More Expressive 2D Deterministic Automata*), *AGM*, *Mráz–Průša–Wehar* / *Fernau–Paramasivan–Schmid*, *Cécé–Giorgetti* (*DLT 2011*), and `J-DREC`/`U-DREC`/`S-DREC`/`C-DREC`. `0` hits resolving Open Problem #2.

## 3. Non-VoR OA PDFs Scanned via Swift `PDFKit` (`1` Distinct New Work)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `rr7425.pdf` (Cécé–Giorgetti, *Simulations for a Class of Two-Dimensional Automata*, `inria-00527077`, 2010) | 18 | 426,576 | 43,770 | 42,331 | `712d17cf341d7473b8b8421009a40627df523ec0c09a475854eac3d48069a7c7` | `0` hits on `j-drec`/`u-drec`/`s-drec`/`c-drec`/`l-dwa`/`u-dwa`/`s-dwa`/`c-dwa`/`incomparable` (`lonati=1, pradella=2, wang automata=1` refs only) |
| **G3 Total (`1` distinct new work)** | **18** | **426,576** | **43,770** | **42,331** | — | **`0` resolving hits** |

*(Combined with G2 `watch-4`'s `5` disjoint non-VoR OA PDFs [`84` pp., `1,781,226` pdf B, `231,062` UTF-8 B, `225,964` chars] = **`6` distinct non-VoR OA PDFs, `102` pp., `2,207,802` pdf B, `274,832` UTF-8 B, `268,295` chars**.)*

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `CrossRef` `429` (stopped; G2 `CR 200` `0`/`6`).
- Unfetched paywalled/non-OA citers: *CIAA 2011* LNCS 6807, *AGM* (*Fund. Inf.* 2020 / *TCS* 2019 / *SOFSEM* 2013 & 2018), *FPS* (*JCSS* 2018), *MPW* (*TCS* 2021), *Cécé–Giorgetti* (*DLT* 2011; 2010 predecessor `RR-7425.pdf` scanned above), *Krtek–Mráz* 2016, *Otto–Mráz* 2015, *Giammarresi* *IJFCS* 2011, *Průša–Mráz* *IJFCS* 2012, *Simjour* 2017 thesis.
- Broad `LTS` (`100`) / `ZN` (`14`) / `GH` (`18`) noise tails; unavailable anti-bot/maint hosts: `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
