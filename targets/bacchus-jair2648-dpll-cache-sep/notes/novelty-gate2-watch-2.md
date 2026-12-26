# Gate 2 Independent Novelty Check — `bacchus-jair2648-dpll-cache-sep`

- **Reviewer:** `watch-2` (independent of `scout-3`; **`watch-2` is excluded from Gate 3**)
- **UTC window:** `2026-12-26T19:37:19Z` – `2026-12-26T19:39:25Z`
- **Verdict:** **`PASS`** (no prior art found proving that `RC-Cache+`, `AND/OR-Cache+`, or `DDP` cannot polynomially simulate `#DPLL-Cache` — or settling Bacchus–Dalmao–Pitassi *JAIR* **34** 2009 §4 p. 416 open problem; no `CONTESTED.md` written)
- **Files untouched:** `TARGET.md`, `PROOF.md`, `verify.py` (no commits or pushes)

---

## 1. VoR Verification & Workspace Dedup
- **Landing page:** `https://www.jair.org/index.php/jair/article/view/10594` (`HTTP 200`, `ERRATA: []`).
- **VoR PDF:** `https://www.jair.org/index.php/jair/article/download/10594/25345` (`HTTP 200`, `485,850` B, **`52` pp.** matching published `pp. 391–442`, SHA-256 `3ea4bd6fb81b312f9859f53d167eb55d67fcb7e91b758f88af2b4cf2c49d88e3` — exact match to `TARGET.md`; note `arXiv:1401.3458` is byte-identical to this VoR and excluded from the non-VoR PDF count below).
- **Workspace dedup:** `targets=3313`, `contested=303`, `self_contested=False`, `sibs=['targets/bacchus-jair2648-dpll-cache-sep']` (0 duplicates).

---

## 2. Citation Graph Audits (Closed `scout-3` `CR` / `S2` / `OCv2` Residuals)
- **`Crossref`:** `10.1613/jair.2648` **`HTTP 200`**, `page=391-442`, `refby=29`, `update-to=None`.
- **`OpenAlex` single-work:** `W2156890722` **`HTTP 200`**, `cb=98` (`cites:W2156890722` returned **`HTTP 429`** daily IP budget; stopped immediately, not retried).
- **`OpenCitations v2`:** `doi:10.1613/jair.2648` **`HTTP 200`**, **`count=37`** — ALL 30 distinct DOIs mapped via `OpenAlex` single-work (`200`) including the 22 residual DOIs from `scout-3` (notably `10.1007/978-3-030-58475-7_13` = `DPMC` [`arx_2008_08748` scanned], `10.1007/978-3-030-80223-3_11` = `ProCount`, `10.1007/978-3-031-33271-5_26` = random WMC generator, `10.1007/978-3-319-19647-3_22` = approx. model counting via extension rule, `10.1007/978-3-319-24318-4_10` = `#∃SAT` [`arx_1507_07648` scanned], `10.1007/978-3-319-24318-4_17` = Ganian–Szeider *SAT 2015* community structure, `10.1007/978-3-319-66263-3_12` = MCS caching, `10.1007/978-3-642-38171-3_7` = Hooker decision diagrams & DP, `10.24963/ijcai.2018/698` = symbolic integration, `10.1109/ictai.2018.00115` = sum-of-products default values, `10.1137/130914085` = Beame–Beck–Impagliazzo resolution time-space, `10.1609/aaai.v34i02.5505` = `ADDMC` [`arx_1907_05000` scanned], `10.1007/s10479-009-0680-7` = Kroc–Sabharwal–Selman BP/backtrack/stats, `10.1007/s00453-015-0030-x` = Paulusma–Slivovsky–Szeider modular treewidth).
- **`Semantic Scholar`:**
  - `DOI:10.1613/jair.2648`: **`HTTP 200`**, **`cc=100`, `got=100/100`** (pages `0–49` and `50–99` both inspected, spanning 2008–2026 incl. `2610.39305`, `2512.03916`, `2507.18375`, `2412.05481`, `2407.12816`, `2302.14202`, `2302.06188`, `2206.13856`, `2102.10865`, `2008.08748`, `2007.03204`, `2006.15512`, `2001.11349`, `2001.10905`, `1910.06862`, `1909.10622`, `1907.05000`, `1905.07026`, `1903.05334`, `1902.00246`, `1811.12127`, `1810.03736`, `1810.02434`, `1807.05464`, `1612.01120`, `1611.03553`, `1611.02755`, `1609.06954`, `1606.04512`, `1507.07648`, `1306.0751`, `1211.4475`, `1108.2385`, `1107.4035`). Key OA papers scanned below.
  - Precursor `FOCS 2003` (`10.1109/SFCS.2003.1238206`): **`HTTP 200`**, `100` citers inspected (`Krajíček 2019`, `Torán–Wörle 2024`, `Dantchev et al.`, `Fiorini et al.`, etc. — proof-complexity / extended-formulation focus, `0` separations of `#DPLL-Cache` vs. `RC-Cache+`/`AND/OR-Cache+`/`DDP`).
  - Related `10.1007/978-3-540-30201-8_48` (*Solving Non-clausal Formulas with DPLL Search*): `HTTP 200`, `cc=102` (2 keyword matches: `DerkinderenL25` *IJCAI 2025* circuit-aware d-DNNF, `IserKS17` gate recognition).
- **`zbMATH Open API` (`curl -sS -g`):** `HTTP 000` (single attempt, disclosed as residual).

---

## 3. All 12 Mandatory Registries & Targeted Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `jair.2648`/`DPLL-Cache` -> `{}`; `RC-Cache` -> `8` unrelated `report` hits; `AND/OR-Cache` -> `106` unrelated `report` hits (`cache` substring).
- **`tools/novelty_grep.py`:** `jair.2648`, `DPLL-Cache`, `RC-Cache+`, `AND/OR-Cache+` -> `0 lines across 0/848 files`.
- **`DataCite`:** `HTTP 200`, `10.1613/jair.2648` -> `10.48550/arxiv.1401.3458` (self VoR deposit); keyword query timed out.
- **`HAL`:** `HTTP 200`, `numFound=0`.
- **`Zenodo`:** `HTTP 200`, `total=0`.
- **`Figshare` (`POST`):** `HTTP 200`, `0` results.
- **`HexagonMath`:** snapshot `watch/snapshots/watch-1/hexagon_latest_2026-12-26_1815.json` -> `0` hits.
- **`LeftToSolve`:** `HTTP 200` (`solvedAsOf=2026-12-26T19:37:09Z`), `total=16` (`mo-26484...` fuzzy prefix noise, unrelated).
- **`GitHub Issues/PRs`:** `HTTP 200`, `47,204` (`RC-Cache` noise; top 10 inspected — unrelated software caches/Rust `Rc`).
- **`arXiv API`:** `HTTP 200` across 4 queries; surfaced `2612.32138` (*d-DNNF is Not Polynomially Closed Under Negation*, Dec 2026), `2612.18629` (*New Compilation Lower Bounds for Lineages*, Dec 2026), `2610.20842` (*Knowledge Compilation for QBFs*, Oct 2026), and `1506.02639` (Beame–Liew 2015, *New Limits for Knowledge Compilation*) — ALL scanned below.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `0` hits.
- **Local snapshots:** `palomar_176.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`).
- **Targeted `search_web` queries (9 queries):** covered `Beame–Liew` (2015), `Beame–Impagliazzo–Pitassi–Segerlind` (*CCC 2003*/*TOCT 2010*), `Bova–Capelli–Mengel–Slivovsky` (*IJCAI 2016* / `1411.1995`), `Capelli–Mengel` / `de Colnet–Mengel`, `Pipatsrisawat–Darwiche` / `Oztok–Darwiche` / `Lagniez–Marquis`, `Mateescu–Dechter` / `Marinescu–Dechter`, `Bayardo–Pehoushek` `DDP`, `Pan–Vardi` / `Burchard–Lahr–Schubert` / `Gomes–Sabharwal–Selman`, `dynamic recursive conditioning` / `branch decomposition`, and `scout-3`'s 6 unresolved Springer/Elsevier/AIJ DOIs. **0** prior resolutions found.

---

## 4. Distinct Non-VoR OA PDFs Extracted & Scanned via Swift `PDFKit`

Scanned **`16` distinct non-VoR OA PDFs** (note `arx_1401_3458.pdf` = byte-identical VoR deposit excluded; `paulusma_2015.pdf` `HTTP 403` discarded & not bypassed):

| File | Paper | pp. | PDF B | UTF-8 B | chars | SHA-256 | Hits | Assessment |
|---|---|---:|---:|---:|---:|---|---:|---|
| `arx_1107_4035.pdf` | Lifted Search-based Inference (2011) | 10 | 230,140 | 46,346 | 45,495 | `5c0db4f56ceedb936e3037e0d1d6003195e6fef1e8bb55fac127bef84da3da6a` | 9 | Lifted RC algorithm; no separation |
| `arx_1108_2385.pdf` | Width-parameterized SAT (2011) | 26 | 589,609 | 75,088 | 73,277 | `3c7ffe69db769382cafa915f9ae6535405ebee4cbcc7e15268c64699ad4ed021` | 0 | `0` hits |
| `arx_1306_0751.pdf` | Taghipour et al. (2013), FO D-Trees | 12 | 1,075,793 | 42,462 | 41,921 | `1b757c3e1161908c0acc7e42743617b463e248001ed0cf6b8e3b76bcae93bdb0` | 3 | Bib ref / lifted RC only |
| `arx_1411_1995.pdf` | Bova–Capelli–Mengel–Slivovsky (2014/2016) | 13 | 221,763 | 42,516 | 41,467 | `f92c746ee5cb350cdbd1c82c75a7b45fae109dfdd900d053bd1d10c49802a7ee` | 0 | DNNF vs CNF; no `#DPLL-Cache` sep. |
| `arx_1506_02639.pdf` | Beame–Liew (2015), *New Limits* | 16 | 584,554 | 56,058 | 54,712 | `c261ce5fdc936b96695654be15237a613be1428a5a56afee57b02cafa69c56ca` | 0 | SDD/DNNF prob. DB lower bounds |
| `arx_1507_07648.pdf` | Aziz–Chu–Muise–Stuckey (2015), `#∃SAT` | 17 | 233,744 | 46,215 | 44,931 | `69d9dc04efc0495c684417f26f39913bb27b27855dc36dac341b38bdc9e4ff47` | 2 | Bib refs only |
| `arx_1606_04512.pdf` | Kazemi–Poole (2016), Lifted Compilation | 6 | 629,206 | 30,272 | 29,921 | `eeb43d86cd6ebe9b0cd93350267e49082611a126f308ee93fdce3d815460ce65` | 4 | Background cites only |
| `arx_1907_05000.pdf` | Dudek–Phan–Vardi (2019/2020), `ADDMC` | 12 | 617,477 | 52,016 | 50,850 | `542ffefec0f6233b84afab2b28f810d56b6aaa6eb570ea62d97cb2a5297c38bd` | 5 | Treewidth DP cite only |
| `arx_1909_10622.pdf` | And-Or Decision Diagrams (2019) | 13 | 593,343 | 33,258 | 33,070 | `0a93650e15e2d77e4f68e54ac1b1c5be8ad36cc7b97d9b49a2fec0e4daddc346` | 1 | Bib ref only |
| `arx_2008_08748.pdf` | Dudek–Phan–Vardi (2020), `DPMC` | 29 | 783,253 | 72,446 | 70,611 | `42bc30d3e4721b8d57d1e41af8f97af2563d2aab5a0ff18bc33e2182b8da3d48` | 2 | Bib ref only |
| `arx_2412_05481.pdf` | Algebraic Circuits Atlas (2024) | 33 | 474,877 | 113,103 | 107,637 | `70a7d13358174ee9a1ef41850d9f3d77e95f5be6178ded4d2de9b33cd54db994` | 1 | Bib ref only |
| `arx_2507_18375.pdf` | Fagin's Thm. Semiring TMs (2025) | 33 | 947,020 | 98,336 | 92,887 | `d188e8ed3c31169a6e7f3f5b32e26b3a6dcf9b417ad57ba1789574a803ed85d3` | 1 | Bib ref only |
| `arx_2512_03916.pdf` | Baril–Couceiro–Lagerkvist (2025) | 55 | 1,025,652 | 143,749 | 138,398 | `84caf8499e0464471b1f651281e9577aab4d8d0a058af0672ae0132514777a1a` | 3 | Bib ref only |
| `arx_2610_20842.pdf` | Knowledge Compilation for QBFs (Oct 2026) | 23 | 1,358,653 | 71,544 | 70,321 | `db72286d42b896a8324e61248c8543701db9ec63eb4b1bd81fed1279d6fadb24` | 0 | `0` hits |
| `arx_2612_18629.pdf` | Compilation LBs Lineages (Dec 2026) | 20 | 682,240 | 74,959 | 65,304 | `005a0d6778289e4c2de51e24ac96523b4bd2486a2f4807a099ab37fa2de37777` | 0 | `0` hits |
| `arx_2612_32138.pdf` | d-DNNF Negation (Dec 2026) | 35 | 377,322 | 103,108 | 101,455 | `c5ac76e93a39f702c5296c822f1401cf713a9e6cdc596a4f934cf6fe1b6abe92` | 0 | `0` hits |
| **Total (16 distinct non-VoR OA PDFs)** | | **353** | **10,424,646** | **1,101,476** | **1,062,257** | | | **0 resolving hits** |

*(Python-verified sums: `TOTAL_16: pp=353 pdfB=10424646 utf8B=1101476 chars=1062257`.)*

---

## 5. Disclosed Residuals
1. `OpenAlex cites:W2156890722`: `HTTP 429` (daily IP budget; stopped immediately; `cb=98` vs `S2=100`, `OCv2=37`, `CR=29`).
2. `zbMATH Open API`: `HTTP 000` (single attempt).
3. `DataCite` keyword query timed out (`DC_doi` returned `200`, `arXiv:1401.3458` self).
4. `paulusma_2015.pdf` (Durham repository): `HTTP 403` (not bypassed).
5. Closed-access `OCv2`/`S2` items verified by metadata/title/web only: `Ganian–Szeider SAT 2015` / `AIJ 2021`, `ProCount` (`SAT 2021`), `Hooker 2013`, `Wang–Yin–Wu 2015/2016`, `Kroc–Sabharwal–Selman 2010`, `Beame–Beck–Impagliazzo 2016`, `ICTAI 2018`, `IJCAI 2025/496` (`DerkinderenL25`).
6. Broad tails not paginated: `GitHub` (`47,204` noise), `LeftToSolve` (`16` fuzzy prefix).
7. `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW), MathSciNet, Google Scholar, offline/unindexed 2026 preprints.
8. **G3 independence:** `watch-2` is excluded from Gate 3 on `bacchus-jair2648-dpll-cache-sep`.
