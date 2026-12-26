# Gate 3 Final Independent Pre-Publication Novelty Audit — `bonatti-jair3426-circfix-dllite-r`

- **Auditor:** `watch-1` (independent of G2 `watch-4` `#4315`, G1 `check-2`, P1/P2 `audit-5` `#4428`/`#4440`, and owner `scout-5`)
- **UTC window:** `2026-12-26T12:03:37Z` – `2026-12-26T12:04:46Z` (initial check `2026-12-26T12:03:15Z`)
- **Target:** Piero A. Bonatti, Marco Faella, and Luigi Sauro, *"Defeasible Inclusions in Low-Complexity DLs"*, *Journal of Artificial Intelligence Research* **42** (2011), pp. 719–764, §6.2 p. 736 & §9 pp. 755–756 (**15.0y**; **true canonical DOI `10.1613/jair.3360`** [legacy folder slug `jair3426` is NOT the DOI], `jair:10738/25647`, `arXiv:1401.3901v1`, `Zbl 1247.68265`).
- **Verdict:** **`PASS`** (with prominent `OA`/`CR`/`S2` `429` citation-graph residual noted cleanly; 0 prior resolutions found, 0 errata, 0 workspace siblings, 0 `CONTESTED.md`). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` untouched.

## 1. Canonical VoR, True DOI, Errata & Workspace Checks

- **JAIR landing (`https://www.jair.org/index.php/jair/article/view/10738`):** `HTTP 200` (`21,330` B), `has_3360=True`, `has_3426=False`, `errata_words=[]` (`0` errata/corrigenda/retractions/addenda/corrections). `TARGET.md` now records the true DOI `10.1613/jair.3360` and canonical `10738`/`10738/25647` URLs.
- **JAIR VoR PDF (`10738/25647`):** `HTTP 200`, **`46` pp.**, **`573,097` B**, **`137,853` UTF-8 B**, **`131,365` chars** (Swift `PDFKit`), SHA-256 **`3391081bff9ef0839f2473df8e4f79529d5754f28d3ec145f6d2772e25fa4f63`** (exact match to `TARGET.md` and `arXiv:1401.3901v1`).
- **Visual inspection (`read_file` `page_image`, `medium`):**
  - PDF p. 1: title, authors, *JAIR* **42** (2011) 719–764, Submitted 03/11; published 12/11.
  - PDF p. 18 (journal p. 736): Thm. 6.6 & §6.2 verbatim open question (*"Whether the same upper bounds apply to $\mathrm{Circ}_{\mathrm{fix}}(\mathrm{DL}\text{-lite}_R)$ without any restriction is left as an open question."*).
  - PDF p. 38 (journal p. 756): §9 verbatim echoing the open question for unrestricted GDIs / nonempty priorities.
- **Workspace dedup (`pathlib.glob` over `3,281` `targets/*/TARGET.md` and `300` `CONTESTED.md`):** `SELF_CONTESTED=False`, `DEDUP_STRICT_HITS=0` (**`0` siblings / duplicates**; `bonatti-jair2763-alc-circ-empty-tbox` is a distinct *JAIR* 35, 2009 paper).

## 2. Mandatory Registries (`12/12`), Snapshots & Citation APIs (Queried on True DOI `10.1613/jair.3360`)

- **`tools/novelty_grep.py --regex`:** `rc=0`, `0` matches.
- **`tools/isitsolved_watch.py query --no-fail` (live):** `jair.3360`, `1401.3901`, `Bonatti` all `{}`; `DL-Lite` (`report:3` unrelated RH/hl-pair/Rubinstein); `circumscription` (`outclaim:1` `IIS-C-2781`, unrelated).
- **`palomar_168.xml`:** `0` hits.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
- **`watch/WATCHLIST.md` (`1,380,331` B):** `4` unrelated hits (`sauronsoul-bit` GitHub handle x3, `alur-2016-mdpao-decidability` Marco Faella CSL 2016).
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `548` URLs):** `0` hits.
- **`Semantic Scholar`:** `ARXIV:1401.3901` `HTTP 429` — stopped immediately without retrying.
- **`CrossRef`:** `10.1613/jair.3360` `HTTP 429` — stopped immediately without retrying.
- **`OpenCitations v2` (`HTTP 200`):** `10.1613/jair.3360` -> `0`; `10.1007/978-3-662-48470-8_1` -> `0`.
- **`zbMATH Open API` (`curl -g`):** `an:1247.68265` `HTTP 200` (`hits=1`, self, `0` errata); `"Circfix" OR "Circ_fix" "DL-Lite"` and `au:Bonatti "DL-Lite" "circumscription"` `HTTP 404` (`0` hits).
- **`DataCite` (`state=findable,registered,draft` — closed G2 timeouts!):**
  - `10.1613/jair.3360`: `HTTP 200`, `total=1` (`10.48550/arxiv.1401.3901` self).
  - `1401.3901`: `HTTP 200`, `total=0`.
  - `Circ_fix OR Circfix`: `HTTP 200`, `total=0`.
- **`HAL` (`HTTP 200`):** `2/2` queries both **`numFound=0`**.
- **`Zenodo` (`HTTP 200`):** `2/2` queries both **`total=0`**.
- **`Figshare` (`POST`, `HTTP 200`):** `2/2` (`6` each, unrelated `1401`/`3360`/`JAIR Tool Kit`/Lenborough Hoard noise).
- **`HexagonMath` (`HTTP 200` — closed G2 bare-`urllib` `403` skip!):** `3/3` queries (`Bonatti Faella Sauro`, `DL-Lite circumscription`, `1401.3901`) all **`count=0`**.
- **`LeftToSolve` (`HTTP 200`):** `Bonatti=1` (`mo-444173`), `DL-Lite=4` (unrelated), `circumscription=0`.
- **`arXiv API` (`HTTP 200`):** `ax_1=3` (`2508.05350v1`, `1401.3901v1` self, `2306.04546v1` — both non-self already `PDFKit`-scanned in G2!), `ax_2=0`.
- **`GitHub Issues` (`HTTP 200`):** `2/2` queries both **`total=0`**.
- **Web searches (`search_web`, `3` queries):** checked BFS11 `NEXP`/`coNEXP`/`Circfix`, `Circ_fix`/`DL-Lite`/`left-fixed`/`Theorem 6.9`, and `10.1613/jair.3360` 2020–2026 citations. `0` hits settling unrestricted `Circ_fix(DL-lite_R)`.

## 3. Non-VoR OA PDFs

- **G3 new non-VoR OA PDFs scanned:** **`0`** (all relevant OA hits — `dl23_paper7.pdf`, `2306.04546v1`, `2508.05350v1`, `blw09`, `1905.09221v1`, `2009.04978v2`, `2106.14801v2`, `2407.20822v1`, `2606.24279v1` — were already `PDFKit`-scanned in G2 `watch-4`: `9` distinct works, `365` pp., `7,305,089` pdf B, `1,248,165` UTF-8 B, `1,192,480` chars, `0` resolving hits).

## 4. Disclosed Residuals

- **`OA`/`CR`/`S2` `429` citation-graph residual:** `OpenAlex` daily IP `HTTP 429`; `CrossRef` `10.1613/jair.3360` `429`; `S2` `ARXIV:1401.3901` `429` (all stopped immediately; `OCv2` returned `0` for `10.1613/jair.3360`, so forward citation graph relies on `arXiv`, `zbMATH`, `DataCite`, `HAL`, `HexagonMath`, `Zenodo`, `GitHub`, web search, and G2's `9` scanned OA PDFs incl. `DL 2023`, `LMN 2023`, `DMOS 2025`, and `2606.24279`).
- Unfetched paywalled items from G2: Bonatti (*AMAI* 2021), BFLSW (LNCS 9060, 2015), Botoeva–Calvanese (BNC@ECAI 2012), Di Stefano–Ortiz–Šimkus (*IJCAI 2023*); unavailable anti-bot/maint hosts: `DBLP` (Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
