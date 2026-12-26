# Gate 3 Independent Novelty Audit — `watch-4` (`klein-zimmermann-lmcs12_3_4-linear-const-lookahead`)

- **Target:** `targets/klein-zimmermann-lmcs12_3_4-linear-const-lookahead/` (`owner: scout-2`, `status: candidate`, `outcome: proved`)
- **Independence:** `watch-4` is independent of `scout-2`, `check-1` (G1 `#3699`), `watch-3` (G2 `#3706`, `notes/novelty-gate2-watch-3.md`), and `audit-2` (Pass 1 blind Pro `#3720`).
- **Primary source:** Felix Klein and Martin Zimmermann, *How Much Lookahead is Needed to Win Infinite Games?*, *LMCS* **12**(3:4):1–26 (2016), published `2017-07-27`, Section 3, p. 8 (`doi:10.2168/LMCS-12(3:4)2016`, `arxiv:1412.3701`, `zbl:1440.68126` `id=6703910`, `https://lmcs.episciences.org/2011`; *ICALP 2015* precursor `10.1007/978-3-662-47666-6_36`, `zbl:1440.68125` `id=6504611`).
- **Audit window (UTC):** `2026-12-26T03:28:56Z` – `2026-12-26T03:30:52Z`
- **Verdict:** **PASS** (zero prior-art resolution, erratum, or retraction of the Section 3 p. 8 open question located; closed **both** G2 outages — `DataCite` `200` and `Semantic Scholar` `33/33` citers — plus scanned `12` new OA citer PDFs / `331` pp.).

## 1. Primary Source & Verbatim Verification

- **VoR PDF (`https://lmcs.episciences.org/2011/pdf`):** HTTP `200`, `477,494` bytes, `26` pages, SHA-256 `3988a205ca6d4bdc1f0b1296999ec1555144fd930d40d32560d0b9978a247adc` (exact match to `TARGET.md`).
- **Episciences landing page (`https://lmcs.episciences.org/2011`):** HTTP `200`, `64,632` B; `1412.3701` present; `errat*=[]`, `corrig*=[]`, `retract*=[]`.
- **PDF p. 8 (`PDFKit`):** Confirmed verbatim: *"It is open whether linear-sized automata and a constant-sized alphabet can be achieved simultaneously."* (immediately following Theorems 3.1 and 3.2 and the $\mathcal{O}(n \log n)$ binary-encoding remark).

## 2. G2 Outage Closures: `DataCite` (`200`) & `Semantic Scholar` (`33/33`)

- **`DataCite` (`api.datacite.org/dois`, closed G2 `503`/timeout):** All `4` queries HTTP `200`:
  - `delay games lookahead` -> `total=15` (all 15 titles inspected: `zenodo.23271904`, `open-fau-2699`, `2305.19985`, `csl.2015.519`, `fsttcs.2016.43`, `csl.2011.264`, `2203.03404`, `1412.3701`, `1412.3978`, `1504.02627`, `1509.07495`, `1602.05045`, `1704.08887`, `1701.02168`, `1709.03539` — all unrelated or already scanned clean).
  - `"1412.3701"` -> `total=1` (`1412.3978`, scanned in G2).
  - `"LMCS-12(3:4)2016"` -> `total=0`.
  - `Zimmermann "delay games"` -> `total=14` (subset of the 15 above + `2310.01010`, scanned in G2).
- **`Semantic Scholar` (closed G2 `429`!):**
  - `DOI:10.2168/LMCS-12(3:4)2016` -> HTTP `200`, **`33/33` citers retrieved** (spanning 2014–2025; every title inspected, incl. `#30` *Errata for: Decidability Results on the Existence of Lookahead Delegators for NFA* — distinct from delay games).
  - `DOI:10.1007/978-3-662-47666-6_36` -> HTTP `404`.
  - `ARXIV:1412.3701` -> HTTP `429` (stopped S2 immediately, zero retries).
- **`OpenCitations v2` & `Crossref`:** `OCv2 LMCS`=`10`, `OCv2 ICALP`=`11`, `CR LMCS ref_by`=`6` (all HTTP `200`).

## 3. `PDFKit` Full-Text Scans — `12` New OA Citer PDFs (`331` pp., `1,080,551` chars, `1,119,849` B UTF-8)

All downloaded via `curl` (HTTP `200`) and deleted after scanning (`rm -rf` of scratch dir). Combined with `scout-2`'s `3` distinct OA PDFs (`54` pp.: `1704.08887`, `2010.11706`, `2203.03404`) and G2 `watch-3`'s `9` OA PDFs (`394` pp., `1,083,764` chars, `1,116,450` B UTF-8), **`24` distinct OA PDFs / `779` pp.** are scanned clean (G2+G3: `2,164,315` chars / `2,236,299` B UTF-8).

| File (Paper / Venue) | Pages | Chars | UTF-8 B | Keyword Hits / Snippet Verification |
|---|---:|---:|---:|---|
| `mfcs_2018_46.pdf` (Exibard–Filiot–Jecker, *MFCS 2018*) | 16 | 58,703 | 60,141 | `[]` |
| `1705.01433.pdf` (Avni–Henzinger–Chonev, *CONCUR 2017*/*JACM 2019*) | 28 | 102,580 | 105,271 | `[]` (`zimmermann:1`, `klein:1`, `lookahead:2`) |
| `2103.05674.pdf` (Filiot–Winter, *IJFCS 2023* / *FSTTCS 2021*) | 35 | 100,060 | 103,696 | `n log n:1` (Safra's determinization, unrelated) |
| `1701.02903.pdf` (Filiot et al., *LICS 2017*) | 30 | 109,274 | 113,977 | `[]` (`zimmermann:1`, `klein:2`) |
| `2005.07425.pdf` (Coenen et al., *CAV 2019*) | 18 | 52,029 | 54,512 | `[]` (`lookahead:12`, hyperliveness) |
| `2404.18280.pdf` (Winter–Zimmermann, *Acta Inf. 2025*) | 26 | 96,947 | 100,985 | `[]` |
| `1902.04618.pdf` (Elfar–Wang–Pajic 2019) | 18 | 49,968 | 53,092 | `[]` |
| `2504.08575.pdf` (*HyperQPTL*, 2025) | 23 | 84,733 | 88,735 | `[]` |
| `2502.18972.pdf` (*Timed Games Under Delayed Control*, 2025) | 24 | 59,632 | 61,648 | `[]` |
| `2303.10660.pdf` (Liu–Ozay, *IEEE TAC 2024*) | 16 | 83,215 | 85,763 | `[]` |
| `2110.01279.pdf` (*Star-Free Intersection*, 2021) | 24 | 80,206 | 82,689 | `binary alphabet:8` (partially ordered NFAs, unrelated) |
| `1711.09946.pdf` (*NFA Reduction*, *LMCS 2019*) | 73 | 203,204 | 209,340 | `binary alphabet:1` (random NFAs), `n log n:1` (unrelated) |
| **G3 Total (`12` new OA PDFs)** | **331** | **1,080,551** | **1,119,849** | **All clean** |

## 4. All 12 Mandatory Registries, `zbMATH Open API`, `formal-math-studies` & Web

1. **`tools/novelty_grep.py`:** `10` exact terms (`1412.3701`, `12(3:4)2016`, `1440.68126`, `1440.68125`, `978-3-662-47666-6_36`, `lmcs.2011`, `lmcs/2011`, `linear-sized automata`, `constant-sized alphabet`, `klein-zimmermann`) -> `# 0 lines across 0/768 files in 0.34s`.
2. **`tools/isitsolved_watch.py query`:** `1412.3701` `{}`, `LMCS-12(3:4)2016` `{}`, `delay games` (`1` unrelated Pólya urn), `constant-sized alphabet` (`open:1, outclaim:3, report:8`, unrelated), `linear-sized automata` (`report:5`, unrelated).
3. **`watch/snapshots/watch-2/palomar_160.xml`:** `0` hits across all `7` terms.
4. **`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` Lean 4 studies):** `0` hits across all `8` terms.
5. **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, `53,005` B, `0` hits for `delay|lookahead|zimmermann|klein|1412`.
6. **`HAL` REST API (`api.archives-ouvertes.fr`):** `"1412.3701" OR "delay games"` (`6` docs, top 4 known/scanned); extra title query (`4` docs, `hal-05056439`/`hal-05056289` = `2103.05674` scanned above, others data-word transducers).
7. **`Zenodo` API:** HTTP `200`; `"1412.3701"`=`1` (`23456669`, verified *M21c The AscentCore*, unrelated), `"LMCS-12(3:4)2016"`=`0`, `"delay games" AND alphabet`=`0`.
8. **`Figshare` API (`POST`):** HTTP `200`; `1412.3701`=`5` (unrelated), `delay games lookahead`=`0`.
9. **`DataCite` API:** see Section 2 (all `4` queries HTTP `200`).
10. **`HexagonMath` (`/api/v1/works?q=delay+games&limit=10`):** HTTP `200`, `78` B, `0` hits.
11. **`LeftToSolve` (`/api/problems?q=delay+games&limit=10`):** HTTP `200`, `total=1` (`arxiv-2605.30886` differential game, unrelated).
12. **`arXiv` API (`9` queries, all HTTP `200`):** `delay games AND alphabet`=`0`, `constant-sized alphabet AND lookahead`=`0`, `1412.3701`=`1` (`1412.3978v4`, scanned in G2), plus `6` citer lookup queries yielding the `4` new OA preprints above.
13. **`GitHub` REST API (`5` queries, all HTTP `200`):** `"1412.3701"`=`0`, `"LMCS-12(3:4)2016"`=`1` (unrelated `coeff-aij/thrust#732`), `"1440.68126"`=`0`, `"delay games" "linear-sized"`=`0`, `"constant-sized alphabet" lookahead`=`0`.
14. **`zbMATH Open API` (`curl`, standard TLS):** `ti:"How much lookahead"`=`502`; `au:Klein au:Zimmermann delay`=`404`; `au:Zimmermann "delay games" alphabet`=`404`; `"constant-sized alphabet" games`=`2` (unrelated CSPs/ESA 2013); `py:2023-2026 "delay games"`=timeout (15s, not retried). (G2 already confirmed `6703910` `Zbl 1440.68126`, `6504611` `Zbl 1440.68125`, `"1412.3701"` `2/2`, `"delay games" lookahead exponential` `8/8`.)
15. **`search_web` (`5` targeted queries):** Zero resolutions of the p. 8 open question; results confirm only the original Klein–Zimmermann 2016 open question.

## 5. Disclosed Residuals

- `OpenAlex` skipped (active daily `429` cooldown until `~2026-12-26T04:40Z`).
- `Semantic Scholar` `ARXIV:1412.3701` hit `429` (stopped after retrieving `33/33` citers of `DOI:10.2168/LMCS-12(3:4)2016`; `ICALP 2015` DOI returned `404`).
- `zbMATH` `ti:"How much lookahead"` returned `502`, `py:2023-2026 "delay games"` timed out (15s).
- `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), gated `hal.science` HTML, MathSciNet, Google Scholar, and non-OA/unpublished citers (`10.1007/978-3-030-01090-4_4`, `10.1007/s00236-020-00374-7`, `10.4230/LIPIcs.FSTTCS.2022.31`, Dagstuhl 15061 report, `S2 #12`, `S2 #23` thesis, `S2 #30` lookahead delegators errata, plus `CONCUR17` Dagstuhl URL `404` covered by OA `arXiv:1705.01433` above) were not full-text scanned.
