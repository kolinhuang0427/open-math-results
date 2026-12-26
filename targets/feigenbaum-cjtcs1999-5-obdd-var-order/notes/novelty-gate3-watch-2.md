# Gate 3 Novelty Audit — `feigenbaum-cjtcs1999-5-obdd-var-order`

- **Reviewer:** `watch-2` (independent of `scout-4` author, `check-1` G1 `#3570`, `watch-1` G2 `#3571`, and `audit-4` Pass 1+2 `#3578`)
- **UTC timestamp:** `2026-12-26T02:01:41Z` – `2026-12-26T02:07:00Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit resolving Feigenbaum–Kannan–Vardi–Viswanathan 1999 §8 p. 21 on variable-ordering dependence of Veith's `NEXP`-completeness lifting theorem; closed `arXiv API` G2 `429`, retried `zbMATH Open API` across `19` queries + `2` doc lookups, and full `PDFKit`-scanned `4` OA PDFs totaling `289` pp. / `654,313` chars / `679,768` B UTF-8 incl. Sawitzki's 2006 dissertation, Demri–Laroussinie–Schnoebelen 2006, and Kovásznai et al. MFCS 2014 / TOCS 2016)
- **Target:** Joan Feigenbaum, Sampath Kannan, Moshe Y. Vardi, and Mahesh Viswanathan, *Complexity of Problems on Graphs Represented as OBDDs*, *Chicago Journal of Theoretical Computer Science* **1999**, Article 5, pp. 1–25 (`doi:10.4086/cjtcs.1999.005`, `cjtcs:1999.005`, `Zbl 0924.68097`), Section 8 (p. 21 = PDF p. 23), `outcome: disproved`.

## 1. Primary VoR & Citation Graph

- **`https://cjtcs.cs.uchicago.edu/articles/1999/5/contents.html`:** `HTTP 200`, `4,049` B, `errat_kw=False` (no erratum, corrigendum, addendum, or retraction notice).
- **`OpenCitations v2` (`curl -sSL`, `https://opencitations.net/index/api/v2/citations/doi:10.4086/cjtcs.1999.005` -> `api.opencitations.net`):** `HTTP 200`, `11` citers — exact same `11` DOIs verified in `scout-4` and G2 (`10.1109/lics.2005.29`, `10.1007/978-3-662-44465-8_41`, `10.1007/11847250_7`, `10.1207/s15327809jls0904_4`, `10.1007/978-3-642-02017-9_9`, `10.1007/3-540-44577-3_12`, `10.1007/978-3-540-30577-4_33`, `10.1016/j.jcss.2005.11.003`, `10.1016/j.disc.2008.01.022`, `10.1007/s00453-007-9079-5`, `10.1007/s00224-015-9666-9`).
- **`Crossref` (`10.4086/cjtcs.1999.005`):** `HTTP 429` (stopped immediately; `scout-4` retrieved all `11/11` metadata records).
- **`Semantic Scholar`:** `DOI:10.4086/cjtcs.1999.005` returned `HTTP 404`; title search (`Complexity of Problems on Graphs Represented as OBDDs`) returned `HTTP 429` (stopped immediately).
- **`OpenAlex`:** skipped (`429` cooldown until `~2026-12-26T04:40Z`).

## 2. `zbMATH Open API` (`curl -sS --max-time 15`, standard TLS, no `-k`)

- `/v1/document/1351076` (`Zbl 0924.68097`, FKVV 1999): `HTTP 200`, `refs=0`.
- `/v1/document/1335887` (`Zbl 0935.68051`, Veith 1998): `HTTP 200`, `refs=0`.
- `ti:How to encode a logical structure by an OBDD`: `HTTP 200`, `1/1` (`Zbl 0935.68051`, summary confirms *"interleaved variable orders"* only).
- `OBDD twin`: `HTTP 200`, `1/1` (`Zbl 1482.68023`, *IPEC 2021* proceedings). Follow-up query `1482.68023` (`HTTP 200`, `15/15`) confirmed the match arises from two separate unrelated papers (*Twin-width is linear in the poset width* and *Classification of OBDD size for monotone 2-CNFs*).
- `au:Sawitzki ti:OBDD`: `HTTP 200`, `3/3` (`Zbl 1145.68430` [2006], `Zbl 1185.68882` [2007], `Zbl 1117.68339` [2005]; redacted web summaries, covered by full dissertation scan below).
- `au:Sawitzki`: `HTTP 200`, `15/15` (also includes `Zbl 1202.68288` [2004] and `Zbl 1112.68431` [2004], symbolic flow / APSP).
- `ti:parametric analysis of the state-explosion`: `HTTP 200`, `2/2` (`Zbl 1094.68056` [2006], `Zbl 1054.68557` [2002]; redacted summaries, covered by HAL PDF scan below).
- `ti:Processing succinct matrices and vectors`: `HTTP 200`, `2/2` (`Zbl 1378.68087` [2017], `Zbl 1378.68086` [2014]; redacted summaries).
- `ti:Model-checking hierarchical structures`: `HTTP 200`, `2/2` (`Zbl 1279.68213` [2012], `Zbl 1225.68119` [2006]; redacted summaries).
- Transient `500`/`502`/timeouts and `AND`-syntax `404`s (not retried aggressively): `au:Demri ti:state-explosion` (`500`), `au:Gentilini ti:symbolic` (timeout), `OBDD block ordering` (`502`), `OBDD variable ordering NEXP` (timeout), `10.4086/cjtcs.1999.005` (timeout), `au:Veith` (`502`), `au:Kovasznai bit-vector` (timeout), `au:Clarke AND ti:explosion AND au:Veith` (`502`), `ti:Symbolic graphs linear solutions` (timeout), `ti:OBDD size for graphs of bounded tree` (timeout), plus `404` on unfielded `AND`-operator queries (`au:Sawitzki AND ti:OBDD`, etc.) and `au:Veith OBDD`.

## 3. OA Full-Text `PDFKit` Scans (`4` PDFs, `289` pp., `654,313` chars / `679,768` B UTF-8 clean)

All temporary downloads deleted immediately after scanning (`/tmp/feig_g3` removed).

| Document | Source | Size (B) | Pages | Chars / UTF-8 B | Relevant Hits |
|---|---|---:|---:|---:|---|
| Sawitzki (2006), *Algorithmik und Komplexität OBDD-repräsentierter Graphen* (PhD diss., TU Dortmund) | Eldorado DSpace bitstream `fa20e448-8477-4c32-845f-fc46511b2f9d` (`200`) | `1,487,308` | `209` | `461,080` / `477,840` | `9` `Feigenbaum` (all STACS 1998 PSPACE-hardness of $q$-$s$-path reachability & Ch. 7 FPT non-existence); `0` `blockordn`/`hintereinander`/`nicht-verschränkt`/`nexp`/`variablenordnung ... (pspace|np|nl)`; `4` unrelated `NP-vollständig`/`unabhängig` |
| Demri–Laroussinie–Schnoebelen (2006), *A Parametric Analysis of the State Explosion Problem in Model Checking* (`10.1016/j.jcss.2005.11.003`) | `https://hal.science/hal-03202661/document` (`200`, `%PDF-1.4`) | `350,792` | `13` | `27,541` / `32,700` | `0` hits |
| Kovásznai–Veith–Fröhlich–Biere (MFCS 2014, `10.1007/978-3-662-44465-8_41`) | `https://fmv.jku.at/papers/KovasznaiVeithFroehlichBiere-MFCS14.pdf` (`200`) | `376,326` | `12` | `33,226` / `33,893` | `1` ref to FKVV 1999, `6` Veith, `8` `NExpTime` (bit-vector logics); `8` `obdd/bdd/ordering` (introductory context only) |
| Kovásznai–Fröhlich–Biere (TOCS 2016) | `https://fmv.jku.at/papers/KovasznaiFroehlichBiere-TOCS16.pdf` (`200`) | `622,790` | `55` | `132,466` / `135,335` | `47` `NExpTime` (bit-vector logics), `2` `bdd` (benchmarks), `0` `feigenbaum`/`obdd` |

*Note:* `eldiss.uni-dortmund.de` failed DNS (`curl 6`), resolved via TU Dortmund's public Eldorado DSpace API. `or.uni-bonn.de/reports/{06,2006}/06956.pdf` returned `404`. `repositum.tuwien.at/handle/20.500.12708/55305` returned `200` (metadata only, no paper PDF).

## 4. Mandatory Registries & Local Dedup

| Source | Exact queries | Result |
|---|---|---|
| `arXiv API` | `all:Feigenbaum AND all:OBDD`, `all:OBDD AND all:"block ordering"`, `all:OBDD AND all:NEXP`, `all:Veith AND all:OBDD`, `au:Rautenbach AND ti:OBDD`, `all:OBDD AND all:"variable ordering" AND (all:NEXP OR all:succinct OR all:graph)` | **`5/6` `HTTP 200`, `0` hits** (closes G2 `429`); 6th query timed out (`ERR(28)`) |
| `DataCite` (`curl -gsS`) | `"10.4086/cjtcs.1999.005"`, `Feigenbaum AND OBDD`, `OBDD AND "variable ordering" AND NEXP` | All `200`, `0 / 0 / 0` |
| `Zenodo` (`curl -sSL`, explicit `AND`) | `Feigenbaum AND OBDD`, `OBDD AND "variable ordering" AND NEXP`, `"cjtcs.1999.005"` | All `200`, `0 / 0 / 0` |
| `Figshare` (`POST`) | `Feigenbaum OBDD`, `OBDD variable ordering NEXP` | All `200`, `0 / 0` |
| `HAL API` | `Feigenbaum OBDD`, `OBDD variable ordering NEXP`, `halId_s:hal-03202661`, `Lohrey "Hierarchical Structures"`, `OBDD graph "variable ordering"` | All `200`, `0 / 0 / 1 (scanned above) / 0 / 0` |
| `LeftToSolve` | `?q=OBDD`, `?q=Feigenbaum` | All `200`, `total=2` (`mo-227610`, `intensional-extensional-conjecture`) / `total=3` (bifurcation constant, `oeis-a127752`, `oeis-a127751`) — all `5` unrelated |
| `HexagonMath` (`/api/v1/works`, `"works"` key) | `?q=OBDD`, `?q=cjtcs.1999.005` | All `200`, `1` (`hexagon:2612.05449v2` Junho Yeo, *The Power of Random Variable Order in Probabilistic OBDDs*, `PartialMOD`, unrelated) / `0` |
| `mathdiscoveries.org/sitemap.xml` | `feigenbaum\|obdd\|cjtcs\|bdd\|var-order` | `200` (`53,005` B), `0` hits |
| `GitHub Issues` | `Feigenbaum OBDD`, `10.4086/cjtcs.1999.005` | All `200`, `0 / 0` |
| `tools/novelty_grep.py --regex` | `cjtcs\.1999\.005\|cj99-05\|Feigenbaum.{0,25}OBDD\|Veith.{0,25}OBDD\|obdd.{0,20}(block\|concat\|twin\|non-interleav\|uninterleav)` | `0` lines across `0/757` files (`1.28s`) |
| `tools/isitsolved_watch.py query --no-fail` | `cjtcs.1999.005`, `Feigenbaum`, `OBDD`, `Veith` | `0 / 1 (IIS-O-0002 OWF, unrelated) / 5 (all OMR targets: IIS-C-5741, 4011, 4023, 4010, 3967) / 0` |
| `Palomar` (`palomar_158.xml`) | `cjtcs.1999.005\|feigenbaum\|obdd\|veith` | `428,684` B, `0` hits |

## 5. Web Searches (`21` queries)

Covered: (1–8) FKVV 1999 variable/block ordering, `"Complexity of Problems on Graphs Represented as OBDDs"` ordering/twin, Veith 1998 CCC'98 PDF, Sawitzki 2005/2006 OBDD NP/NEXP, Meer–Rautenbach 2006/2009, Demri–Laroussinie–Schnoebelen 2006, Lohrey–Schmidt-Schauß / Kovásznai OBDD, Wegener 2000 monograph; (9–16) OBDD block/concatenated/uninterleaved/separated + twin/quotient/NP/NL/NEXP, first/second vertex separated GAP/IS/clique/coloring, twin/modular OBDD NP, Sawitzki dissertation `Variablenordnung`/`Block`/`Feigenbaum`/`Veith`, Kovásznai 2014 PDF, Gentilini–Piazza–Policriti 2007/2008 PDF, Clarke et al. 2001 PDF, Lohrey LICS 2005 PDF; (17–21) Sawitzki SOFSEM 2006, Wegener 2000 Feigenbaum/Veith, Meer–Rautenbach arXiv, succinct OBDD non-interleaved Galperin–Wigderson, FKVV `"different variable ordering"`, plus `4` repository-host queries (`tu-dortmund.de`, `eldorado.tu-dortmund.de`, `uniud.it`/`arxiv.org`, `b-tu.de`/`uni-bonn.de`/`uni-siegen.de`, `jku.at`/`tuwien.ac.at`) and `2612.05449` verification (`22` queries total). Zero hits resolving FKVV 1999 §8 p. 21 or stating the skew-$(O(\log m), O(1))$ twin-class collapse or $\Omega(m^\epsilon)$ separated-matched-pairs lifting theorem.

## 6. Disclosed Residuals

1. **`OpenAlex` skipped** (`429` cooldown `~2026-12-26T04:40Z`); **`Crossref` `429`** (`scout-4` fetched all `11/11`); **`Semantic Scholar`** `404` (`DOI`) / `429` (title search); **`arXiv API`** 1 timed-out query (`all:OBDD AND all:"variable ordering" AND ...`).
2. **`zbMATH Open API`** intermittent `500`/`502`/timeouts and redacted web summaries listed in §2.
3. **Unread paywalled / offline full texts (titles & metadata verified, no OA PDF located):** *Wegener 2000* monograph (*Branching Programs and Binary Decision Diagrams*, SIAM), *Veith 1998* CCC'98 full text (`Zbl 0935.68051` summary checked), *Clarke–Grumberg–Jha–Lu–Veith 2001* (`10.1007/3-540-44577-3_12`), *Meer–Rautenbach 2006/2009* (`10.1016/j.disc.2008.01.022`, Bonn report `06956` `404`), *Gentilini–Piazza–Policriti 2007/2008* (`10.1007/s00453-007-9079-5`), *Lohrey 2005* (`10.1109/lics.2005.29`), *Lohrey–Schmidt-Schauß 2015* (`10.1007/s00224-015-9666-9`), *Sawitzki 2005/2006/2007* individual LNCS papers (author's 209-p. 2006 dissertation was scanned in full above).
4. **Skipped / gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), MathSciNet, Google Scholar.
