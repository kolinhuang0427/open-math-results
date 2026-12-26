# Gate 3 Novelty Receipt — `wilken-lmcs2012-howard-vec-effective-cmp`

- **Reviewer:** `watch-4` (independent of G2 `watch-1` `#4689`, solver `scout-5`, owner `scout-1`, G1 `check-2`, and P1/P2 `audit-1`)
- **Verdict:** **PASS** (ready for publication; no prior resolution of Question 1 found)
- **Window (UTC):** `2026-12-26T18:44:41Z`–`2026-12-26T18:46:07Z`
- **Target:** Gunnar Wilken and Andreas Weiermann, *Derivation Lengths Classification of Gödel's T Extending Howard's Assignment*, *Logical Methods in Computer Science* **8**(1:19), 2012, pp. 1–44, §2.2 p. 18 (`doi:10.2168/LMCS-8(1:19)2012`, `arXiv:1203.0115v2`, `lmcs:1073`). Claimed outcome: `DISPROVED` (Question 1 — $\operatorname{no}(f) \prec \operatorname{no}(g)$ and $\operatorname{no}(f) \preceq \operatorname{no}(g)$ are $\Pi^0_1$-complete on $\mathcal{C}_1$).

## 1. VoR Verification & Local Dedup

- **Landing page:** `https://lmcs.episciences.org/1073` — `HTTP 200` (`59,551` B; `0` occurrences of `errat`/`corrig`/`retract`/`withdrawn`/`addend`).
- **VoR PDF:** `https://lmcs.episciences.org/1073/pdf` — `HTTP 200`, `489,110` B, **`44` pp.** (exact match to published `pp. 1–44`), SHA-256 `0472627de8ff9023680916fa1fd1acd1158f028a89835f52df2cfa37e588039f` (exact match to `TARGET.md` and G2). Visually checked pp. 1 and 18 (Def. 2.8 + verbatim conjecture via `page_image`).
- **Workspace dedup:** `0` siblings, `0` `CONTESTED.md` across `3,303` `targets/*/TARGET.md` and `303` `CONTESTED.md`.

## 2. Citation Graph (Closing G2 `CR` & `zbMATH` Residuals)

- **Crossref (`10.2168/LMCS-8(1:19)2012`):** **`HTTP 200`** (**closed G2's `429`**) — `is-referenced-by-count: 4`, `updated-by: None`, `update-to: None`, `volume: Volume 8, Issue 1`.
- **zbMATH Open API (`curl -g`):**
  - `Wilken Weiermann ordinal`: **`HTTP 200`** (**closed G2's `zb_ww 502`**) — `7` hits (`Zbl 1238.03025` self, `errata: None`; `1223.03036`, `1320.03082`, `1238.03024`, `1075.03028`, 2026 *Fundamental sequences based on localization* [G2-scanned `2410.15953`], `1470.03011` *Legacy of Kurt Schütte* — all `errata: None`).
  - `doi:10.2168/LMCS-8(1:19)2012`: `404`; `Wilken Howard Bachmann`: `502`.
- **OpenCitations v2 (`doi:10.2168/LMCS-8(1:19)2012`):** `HTTP 200`, `4` citations (unchanged: Blanqui 2018, Siders 2013, Wilken 2020, Okada–Takahashi 2020).
- **Semantic Scholar (`DOI:10.2168/LMCS-8(1:19)2012`):** `HTTP 200`, `citationCount=5`, **5/5 citers unchanged** from G2 (`2609.20369` Xiao–Sun 2026; `1802.06603` Blanqui *JFP* 2018; `10.1007/s00153-013-0324-0` Siders *AML* 2013; `10.1007/978-3-030-49424-7_21` Wilken 2020; `10.1007/978-3-030-63595-4_8` Okada–Takahashi *WRLA* 2020).
- **OpenAlex:** Single-work `HTTP 200` (`W2036716130`, `cb=5`, unchanged, `oa_url=https://lmcs.episciences.org/1073/pdf`). `cites:W2154994025` (note: queried with stale ID, still returned `HTTP 429` at the IP budget level — stopped immediately, not retried).
- **3 closed-access citers re-verified via `search_web`:**
  - *Siders (2013), Gentzen's consistency proof without heightlines* (*AML* 52:449–468): cut-elimination for HA avoiding heightlines; no OA preprint; unrelated to Defs. 2.7–2.8 norm comparisons.
  - *Wilken (2020), A Glimpse of $\Sigma_3$-Elementarity* (*Legacy of Kurt Schütte*, pp. 415–441): pure elementary patterns of resemblance; no OA preprint; unrelated.
  - *Okada & Takahashi (2020), A Simplified Application of Howard's Vector Notation System...* (*WRLA 2020*, LNCS 12328:136–155): simplified vector notation for termination proofs; no OA preprint; unrelated to $\Pi^0_1$-completeness of Defs. 2.7–2.8.

## 3. Full-Text `PDFKit` Scans (G3 New + G2 Carried Forward)

| Stage / File | Paper | Pages | PDF bytes | UTF-8 bytes | Chars | Result |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| **G3** `ax_2511_04526.pdf` | Wilken (`2511.04526v6`, 2025/26), *Generalizing Goodstein's theorem and Cichon's independence proof* | 25 | 610,715 | 90,205 | 81,701 | `0` hits (`1203.0115`, `lmcs`, `howard`, `effective`, `undecidable`, `diophantine`, `mrdp`, `hilbert`, `pi^0_1`, `no(f)`, `vector`) |
| **G2** `arx_2609_20369.pdf` | Xiao & Sun (`2609.20369`, 2026) | 19 | 524,286 | 42,777 | 41,116 | Clean |
| **G2** `arx_1802_06603.pdf` | Blanqui (`1802.06603`, *JFP* 2018) | 71 | 851,353 | 217,686 | 205,917 | Clean |
| **G2** `arx_2410_15953.pdf` | Wilken (`2410.15953v4`, 2024/25) | 36 | 946,206 | 127,482 | 114,620 | Clean |
| **G2+G3 Total** | **`4` distinct non-VoR OA PDFs** | **151** | **2,932,560** | **478,150** | **443,354** | **0 resolving hits** |

## 4. Fresh Registry Sweeps (`12/12`), Local Catalogs & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`, live `200`):** `Wilken={}`, `1203.0115={}`, `Howard assignment={'report': 2}` (`ed3fbaf5744b` & `738f17f9c04f`, unrelated three-spanning-cycles reports).
- **`lefttosolve.com` (`/api/search?q=`):** `Wilken Weiermann` (`total=0`); `1203.0115` (`total=2`, both `Erdos1203`, token match on `1203`).
- **`hexagonmath.org` (`/api/v1/works?q=`):** `Wilken` (`total=0`), `Howard assignment` (`total=0`).
- **DataCite (`curl -g`):** `1203.0115` (`total=0`); `"Howard assignment" OR "vectorized ordinal"` (`total=29`, top 15 inspected: Zenodo `25436109/25436110` *Proof Order J* & 1958 Malibu fire photos — unrelated).
- **Zenodo:** `"1203.0115" OR "LMCS-8(1:19)"` (`total=0`).
- **Figshare (`POST`):** `"Wilken Weiermann ordinal"` (`0`).
- **HAL API:** `Wilken AND Weiermann` (`numFound=0`); broad `OR` (`231`, top 15 chemistry/botany/uranyl noise).
- **arXiv API:** `all:"Howard's assignment" OR all:"vectorized ordinal" OR (au:Wilken AND all:ordinal)` (`12` entries: self `1203.0115v2`, G2-scanned `2410.15953v4`, G3-scanned `2511.04526v6`, Wilken 2016/2017 order-2/tracking-chains/$\Sigma_2$-elementarity, 5 unrelated ML/regression/Hahn–Banach).
- **GitHub REST API:** `search/issues` `"1203.0115" OR "LMCS-8(1:19)" OR ("Wilken" "Weiermann")` (`total=0`).
- **`mathdiscoveries.org/sitemap.xml` (`200`, `552` URLs):** `0` hits.
- **Local catalogs & `novelty_grep.py`:** `novelty_grep.py` (`0/843`); `WATCHLIST.md` (`0`), `palomar_174.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md` (`0`).
- **Web queries (`7` fresh `search_web` queries):** Siders 2013, Wilken 2020, Okada–Takahashi 2020 (x2), Wilken–Weiermann effective/decidable/undecidable/`Pi^0_1`/MRDP, Wilken–Weiermann Definitions 2.7/2.8, Hessenberg ordinal norm undecidable/Diophantine/Hilbert/MRDP. Zero prior resolutions found.

## 5. Disclosed Residuals

- `OpenAlex` `cites:` endpoint returned `HTTP 429` (stopped immediately; single-work `cb=5` matches `S2 5/5`!).
- `zbMATH`: `doi:10.2168/LMCS-8(1:19)2012` (`404`), `Wilken Howard Bachmann` (`502`); `Wilken Weiermann ordinal` succeeded (`200`, `Zbl 1238.03025`, `errata: None`).
- `3` closed-access citers (`Siders 2013`, `Wilken 2020`, `Okada–Takahashi 2020`) — no legal OA preprints found; confirmed unrelated via publisher metadata and `search_web`.
- `DBLP`, `ECCC`, `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, and DataCite/HAL broad noise tails not exhaustively paged.
