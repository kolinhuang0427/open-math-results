# Gate 2 Independent Novelty Check (`watch-1`) — `PASS`

- **Target:** `targets/chatterjee-doyen-henzinger-lmcs2010-nlimavg-iso-cut/`
- **Verdict:** **`PASS`** (no prior public resolution found — neither proof of $\omega$-regularity nor counterexample — for isolated cut-point languages of nondeterministic `LimAvg` automata, Chatterjee–Doyen–Henzinger *LMCS* **6**(3:10) 2010, §3.1 p. 10)
- **Reviewer:** `watch-1` (Gate 2; **`watch-1` excluded from Gate 3** on this target)
- **UTC window:** `2026-12-26T21:44:52Z` – `2026-12-26T21:48:40Z` (assignment `#5147`)
- **Paper:** K. Chatterjee, L. Doyen, and T. A. Henzinger, *Expressiveness and Closure Properties for Quantitative Languages*, *Logical Methods in Computer Science* **6**(3:10), 2010, pp. 1–23 (`doi:10.2168/LMCS-6(3:10)2010`, `lmcs:1084`, `CC BY-ND 2.0`, published Aug. 30, 2010).
- **Prelim & companion versions verified:**
  - Preliminary conference version: **`LICS 2009`**, **`doi:10.1109/lics.2009.16`** (NOT *LICS 2008* — `LICS.2008.28` is unrelated *From Automatic Structures to Borel Structures*).
  - ArXiv deposits: `0905.2195v1` (preprint) and `1007.4018v2` (byte-identical to VoR `lmcs:1084`, SHA-256 `6248a433…18c0` — excluded from non-VoR scan totals).
  - Companion survey/journal paper: *Quantitative Languages*, *ACM TOCL* 2010, **`doi:10.1145/1805950.1805953`** (`OA` `cb=220`, `CR` `refby=118`).

## 1. VoR Visual Verification, Errata & Local Deduplication
- **VoR landing `https://lmcs.episciences.org/1084`:** `HTTP 200`, `93,367` B, `ERRATA_LAND=[]` (`0` errata/corrigenda/retractions).
- **VoR PDF `https://lmcs.episciences.org/1084/pdf`:** `HTTP 200`, `%PDF-1.4`, `315,943` B, **`23` pp.** (`PDFKit`) strictly matching published `pp. 1–23`, SHA-256 `6248a433cc4740229823b24ea9328959ca056147320aa41f0b3f3e5af90a18c0` (exact 64-hex match to `TARGET.md`).
- **Visual `page_image` check:** pp. 1 (masthead `Logical Methods in Computer Science Vol. 6 (3:10) 2010, pp. 1–23`, Submitted Dec. 15, 2009; Published Aug. 30, 2010; *LICS 2009* footnote), 10 (§3.1 verbatim open-question paragraph & Thm. 3.4), and 11 (Thm. 3.5 deterministic `LimAvg` & §3.2 Thm. 3.6) all match `TARGET.md` word-for-word.
- **Local dedup (`3,350` `targets/*/TARGET.md`, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates (`chatterjee-2009-nlimavg-poslimavg` *CONCUR 2009*, `chatterjee-1504.06117-nwa-limavg-sumplus` *LICS 2015*, `qiu-0812.1061`, `ambainis-1507.01988` etc. are distinct papers), `cont` has only unrelated `chatterjee-2009-poscw-asbw-inclusion`, `RESULTS.md` has `0` dupes, `SELF_CONTESTED=False`.

## 2. 3-Venue Citation Graph (`LMCS 2010` + `LICS 2009` + `TOCL 2010`)
- **Crossref:** `LMCS 2010` `HTTP 200`, `refby=21`, `upd=None`; `LICS 2009` `refby=17`; `TOCL 2010` `refby=118`.
- **OpenAlex single-work (`filter=` & `cites:` `HTTP 429` daily IP limit — stopped batch immediately, single-work `200`):**
  - `LMCS 2010` (`W1967389018`): `cb=46`, `retracted=False`
  - `LICS 2009` (`W2102589262`): `cb=58`, `retracted=False`
  - `TOCL 2010` (`W2294334272`): `cb=220`, `retracted=False`
- **OpenCitations v2 (`HTTP 200`):** `LMCS 2010`: `25` rows / `30` DOIs; `LICS 2009`: `18` rows / `19` DOIs; `TOCL 2010`: `129` rows / `132` DOIs; **union = `162` unique DOIs**.
  - **Mapped `162 / 162` (`100%`)** via `OA` single-work (`200`): `131` entries were `2022+` or keyword-matched; `45` had arXiv IDs; `34` highest-signal distinct non-VoR OA PDFs were full-text `PDFKit`-scanned below (`0` resolving hits).
- **Semantic Scholar (`S2`):** `S2_SEARCH` `HTTP 429` (stopped immediately — residual for G3).
- **zbMATH Open:** `TOCL 2010` `HTTP 200` → **`6483119`**; `LMCS 2010` `502`, `ZB_TITLE` `502`, `LICS 2009` `404` (residual for G3).

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `0` lines.
2. **`tools/isitsolved_watch.py query --no-fail`:** `'isolated cut-point'` (`outclaim=1` `IIS-C-1855` fullerene, `report=27`), `'limit-average automata'` (`0`), `'LimAvg'` (`outclaim=1` `IIS-C-6201` `(LimAvg; Sum+)` NWA).
3. **Local snapshots:** `palomar_178.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`3`, all pointing to unrelated `chatterjee-1504.06117-nwa-limavg-sumplus`).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `2` unrelated `cerny-synchronizing-automata` hits.
5. **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `0/0/0`.
6. **`Zenodo` (`/api/records?q=...`):** `HTTP 200`, `total=0/0`.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `n=5/5` (all unrelated biology/plasma/finance/color-vision noise).
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `total=0/0/0`.
9. **`HexagonMath`:** live `/api/v1/works?q=limit-average+automata` `HTTP 200`, `0`; snapshot `hexagon_latest_2026-12-26_2115.json` `0` hits.
10. **`LeftToSolve`:** `HTTP 200`, `limit-average` (`20` unrelated MO/ergodic hits), `isolated cut-point` (`4` unrelated MO hits).
11. **`GitHub` search API:** `repos` `HTTP 200`, `0`; `issues` (`"LMCS-6(3:10)2010" OR "nlimavg"`) `total=3` (all unrelated: `atlas-lean#60996`/`#31590` rewrite termination, `spnet#98` DOI parser).
12. **`arXiv` API (`HTTP 200`):** `arx_iso_limavg` (`0`), `arx_boker_limavg` (`0`), `arx_cdh_quant` (`15`, incl. `0905.2195v1`, `1006.1492v1`, `1302.4248v3`), `arx_factor_limavg` (`0`), `arx_cho16` (`3`, incl. `1606.03598v1`, `1906.11104v1`), plus `degorre_csl10` (`0`), `boker_safety23` (`2307.06016v6`), `daviaud_reynier` (`1803.04756v3`, `2206.13154v1`), `gimbert_oualhadj` (`1104.3054v1`).

## 4. Full-Text OA PDF Scans (`34` Distinct Non-VoR OA PDFs, `PDFKit`, `b'%PDF-'` verified)

*(Excludes VoR-identical `ax_1007_4018v2.pdf`, self-preprint `ax_0905_2195v1.pdf`, and unrelated turbulence `ax_0805.3092v1.pdf`.)*

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) | `iso_ff`* / `limavg` |
|---|---:|---:|---:|---:|---|---|
| `ax_0909_1647v1.pdf` | 22 | 218,308 | 63,141 | 61,882 | `956466e2177ecea3b2b1333318f9b88f54e75aa3500affdff40dad17afe3a38b` | `0` / `99` |
| `ax_1006_1492v1.pdf` | 24 | 233,385 | 66,726 | 64,868 | `728f6b2632829a52dde87ef9de08bd8788db9a7a4cf0a68b80322db8a1e3a997` | `5` / `152` (**near miss**: *det.* expressions only!) |
| `ax_1302_4248v3.pdf` | 32 | 423,872 | 139,759 | 137,222 | `ac14d27df31ff63d403afa13b90c6405f44bb66625dcfa9a267fda7d146c3837` | `0` / `193` |
| `ax_1606_03598v1.pdf` | 19 | 671,902 | 68,767 | 67,760 | `5729fcc136c5d76a91bb1565c0cc9bfbd68b1d88e51059b234d785f0c223318d` | `0` / `69` |
| `ax_1906_11104v1.pdf` | 20 | 585,630 | 68,249 | 66,324 | `9fc39e4af775e28ca9b8e5efa5920d79f0d3a844edcafbdc2d7c2d5ebdb5860a` | `0` / `50` |
| `ax_2110_14238.pdf` | 20 | 728,404 | 70,151 | 68,518 | `ef7af5889fcf9b490dc13c5071d31a85fe7cb6f428c1d1fa693fdb9ea872ad31` | `0` / `4` |
| `ax_2110_14308.pdf` | 27 | 524,705 | 87,633 | 85,880 | `0b0b80409b6d8d7f3ed1e0003ff77eda756b28b5d11d22e4e3fe74e2bc2bd7d5` | `0` / `4` |
| `ax_1504_06117.pdf` | 27 | 392,671 | 127,758 | 126,161 | `6b596608d4dbee89f4762a1d93168e1840e6faf54920dbf9307d8e3336421355` | `0` / `122` |
| `ax_2307.06016v6.pdf` | 53 | 709,584 | 190,593 | 181,749 | `f3bb7f08a4beaf951473eb1799ce5a2a2a3d8c332de44f2316b825ea6f217160` | `0` / `18` |
| `ax_1803.04756v3.pdf` | 23 | 257,878 | 69,938 | 67,421 | `de52c2a69b7794e626b4bbf293d622e0974f437f24b37ba6e99d48fc542ae99e` | `0` / `0` |
| `ax_2206.13154v1.pdf` | 9 | 1,178,302 | 37,538 | 37,029 | `4120eed4ef420754ca1990fc7435f4292179b0d841469505dc5cd771d54dfcc9` | `0` / `0` |
| `ax_1104.3054v1.pdf` | 7 | 113,282 | 15,391 | 14,948 | `708a288c79cf9fe14316a7d648e39aad42d7e2f92ae24bb1cabab0c722ad18e5` | `1` / `0` (1977 prob. aut. ref.) |
| `ax_2501.16088.pdf` | 10 | 534,594 | 29,295 | 28,837 | `b5501c243f3bd7c3363cc2cee05b8410222077c9f131b2c061c993a7fc7ec265` | `0` / `11` |
| `ax_2409.03569.pdf` | 19 | 1,031,688 | 53,244 | 52,471 | `5f9bf564925a12145a895412e16a9dcd7db8717e352408de4cc9e3601de92af5` | `0` / `17` |
| `ax_2403.00390.pdf` | 11 | 201,907 | 40,618 | 39,715 | `4fb57a8a4646d72ad9ff0123ade606c8614a9114ce8e0ff2472acd82b80e0700` | `0` / `2` |
| `ax_2301.11175.pdf` | 29 | 376,611 | 94,896 | 89,991 | `1b9b411b79d5910969fe3d7c0b3fa566ded38afcca9bc6fc5614aac1544e9799` | `0` / `0` |
| `ax_2212.12455.pdf` | 32 | 743,158 | 71,940 | 69,883 | `c14951ebc2205505adacfbdf9768bff636e7708dd92a19c0abf07594e230bd09` | `0` / `0` |
| `ax_2110.01276.pdf` | 48 | 598,103 | 151,344 | 130,475 | `bbb0e41bc2b0f69d75400113ee785eb80eb3e991d1457dcee4ebb97a052cc3c6` | `0` / `12` |
| `ax_2307.08780.pdf` | 54 | 742,193 | 165,210 | 159,216 | `445b97ee5fe4ef1b49de9babda0c48efdb20ef0e624929f02d0ba93cb5942434` | `0` / `9` |
| `ax_2310.09115.pdf` | 31 | 686,061 | 80,444 | 75,787 | `cbc13041db05f6d12640419bb70bccace32384d0fb6f07e424866a183e0df787` | `0` / `1` |
| `ax_2304.05229.pdf` | 35 | 625,817 | 100,891 | 95,441 | `524ed8645f86d28e3d0e65488a693b1881e3a08b288d009114b81477e67df060` | `2` / `0` (Simon/Kufleitner refs only) |
| `ax_1209.1007.pdf` | 24 | 370,400 | 87,278 | 85,064 | `9d48c053cac6120a099489b4f91d998b526a09b9cfbd23c0d394a2605cfeba01` | `0` / `4` |
| `ax_1104.3211.pdf` | 12 | 137,846 | 34,730 | 33,521 | `c247c826a2c2a1214a10ff84ade1ebc6a70742b408131b64f9afb396c6949dbf` | `0` / `28` |
| `ax_1107.1205.pdf` | 14 | 154,533 | 41,892 | 40,183 | `9e5fe46054c9463a1a3448608300be5036b0e9593bb074c2e0657203b104d664` | `0` / `7` |
| `ax_2207.13416.pdf` | 24 | 605,426 | 66,569 | 64,218 | `20cf12875daf4800d2fa04f7fc54fbd2ef953df1bd7d8629098b03539d146104` | `1` / `0` (DSum-RMs only) |
| `ax_1812.06569.pdf` | 28 | 516,769 | 94,289 | 90,940 | `2c5088332d65fa52f42d4df8038adc18f429c030497733e9ca715d8fb45b293b` | `0` / `85` |
| `ax_2105.08353.pdf` | 14 | 679,591 | 80,544 | 78,721 | `c1cb4bd205951061ad7ec22a561a396497dc3b6447697bedac04cda6da936996` | `0` / `0` |
| `ax_1910.08943.pdf` | 17 | 264,654 | 45,225 | 43,790 | `575a9d59cfebb71fe228ad5e863629c212d1103a87c8bf15233769bc710940e0` | `0` / `6` |
| `ax_1908.04625.pdf` | 28 | 696,417 | 93,098 | 90,973 | `e0d48e97c9e4bd1a7773339929c4b3cce1b13141cb3777b18f206edbf329954f` | `1` / `81` (1977 prob. aut. ref.) |
| `ax_1807.03865.pdf` | 58 | 787,330 | 120,108 | 117,410 | `cd0b61cb102385dd8e246b32fd885c95688705829ef42d1b7fc86fccb075b354` | `0` / `0` |
| `ax_1210.3141.pdf` | 30 | 383,397 | 116,331 | 112,760 | `805e9d61adb94c5dfcc87f1d950e0fd0f84d46e7c009b43f555cbc6c2e5252cf` | `0` / `185` |
| `ax_1701.02903.pdf` | 30 | 497,530 | 114,578 | 110,031 | `73436852a221d0c1013ec2889988ef522d2c640bf66c132f2d5f7a7fdb2ada81` | `0` / `0` |
| `ax_1810.09146.pdf` | 42 | 870,203 | 116,232 | 112,566 | `e181c558d46a335f9f86d8566b28f2a147bf719d285c1780b5b30bb82584eba8` | `0` / `40` |
| `ax_1504.07384.pdf` | 26 | 1,016,334 | 76,594 | 74,417 | `83ce537914e629bd2e624176dbd73e430130082db3da6601d18e8b44dc582993` | `0` / `15` |
| **TOTAL (`34` PDFs)** | **`899`** | **`18,558,485`** | **`2,880,994`** | **`2,776,172`** | — | **`0` resolving hits** |

*\*`iso_ff` regex: `isolat\w*\s+(?:cut[\s-]*point|threshold)|factoriz\w*\s+forest`.*

- **Near-miss analyzed:** `ax_1006_1492v1.pdf` (*Mean-payoff Automaton Expressions*, CDH 2010) proves $\omega$-regularity for isolated cut-points of *mean-payoff automaton expressions* (combinations of **deterministic** mean-payoff automata where each product SCC yields an interval $[m_C, M_C]$) — **not** general nondeterministic `LimAvg` automata. (§7 Conclusion confirmed.)

*(Temporary directory `/tmp/cdh_g2/` deleted after extraction.)*

## 5. Fresh `search_web` Queries (`15` queries, `0` resolving hits)
1. `"isolated cut-point" OR "isolated cutpoint" ("LimAvg" OR "limit-average" OR "mean-payoff" OR "mean payoff") ("regular" OR "omega-regular" OR "Büchi" OR "deterministic" OR "decidable" OR "open")`
2. `("Chatterjee" "Doyen" "Henzinger") ("isolated" "cut-point" OR "cutpoint") ("LimAvg" OR "mean-payoff") ("open" OR "resolved" OR "solved" OR "regular" OR "Theorem")`
3. `("Boker" OR "Degorre" OR "Doyen" OR "Otop" OR "Velner" OR "Fijalkow" OR "Gimbert" OR "Daviaud" OR "Reynier" OR "Talbot" OR "Almagor" OR "Kupferman" OR "Bojańczyk") ("isolated cut-point" OR "isolated cutpoint") ("LimAvg" OR "mean-payoff" OR "limit-average")`
4. `"Quantitative Languages" "isolated" "nondeterministic" ("LimAvg" OR "limit-average") ("omega-regular" OR "ω-regular" OR "regular") -2008 -2010`
5. `"factorization forest" ("limit-average" OR "LimAvg" OR "mean-payoff" OR "mean payoff") ("isolated" OR "regular" OR "omega-regular")`
6. `"Degorre" "Doyen" "Gentilini" "Raskin" "isolated" OR "limit-average" OR "mean-payoff" "regular"`
7. `"Udi Boker" ("limit-average" OR "LimAvg" OR "mean-payoff") ("isolated" OR "cut-point" OR "omega-regular" OR "SIGLOG")`
8. `("Boker" "Henzinger" OR "Chatterjee" "Henzinger" "Otop" OR "Brenguier" "Raskin" OR "Daviaud" "Reynier" "Talbot") ("limit-average" OR "LimAvg" OR "mean-payoff") ("isolated" OR "threshold" "omega-regular")`
9. `("Boker" "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026") ("quantitative automata" OR "limit-average" OR "mean-payoff") ("isolated" OR "cut-point" OR "omega-regular")`
10. `("Fijalkow" OR "Gimbert" OR "Oualhadj" OR "Velner" OR "Chadha" OR "Sistla" OR "Viswanathan" OR "Bojańczyk" OR "Droste" OR "Meinecke") ("isolated" "cut-point" OR "cutpoint") ("mean-payoff" OR "limit-average" OR "LimAvg" OR "discounted")`
11. `"Energy and Mean-Payoff Games with Imperfect Information" "CSL 2010" OR "LIPIcs" OR "pdf" OR "doyen"`
12. `"Boker" "Henzinger" ("2011" OR "2014" OR "2023") ("limit-average" OR "mean-payoff" OR "LimAvg") ("automata" OR "determiniz" OR "regular" OR "isolated")`
13. `"Brenguier" "Raskin" 2015 "mean-payoff" OR "limit-average" OR "quantitative"`
14. `"Automata-Based Quantitative Reasoning" "Boker" OR "3617578" ("isolated" OR "cut-point" OR "limit-average" OR "mean-payoff" OR "open")`
15. `"The Complexity of Mean-Payoff Automaton Expression" ("isolated" OR "nondeterministic" OR "LimAvg" OR "omega-regular")`

## 6. Disclosed Residuals (Recommended for Gate 3)
- `S2_SEARCH` `HTTP 429` (stopped immediately — check S2 citations of `LMCS 2010`, `LICS 2009`, and `TOCL 2010` when recovered).
- `OA` `filter=`/`cites:` `HTTP 429` (daily IP budget; all `162/162` `OCv2` DOIs were mapped via `OA` single-work instead).
- `zbMATH` `LMCS 2010`/`title` `502`, `LICS 2009` `404` (`TOCL 2010` `6483119` OK).
- Remaining paywalled/non-arXiv citing papers (e.g., *Degorre–Doyen–Gentilini–Raskin–Toruńczyk* CSL 2010 Springer LNCS pp. 260–274, *Brenguier–Raskin* CAV 2015, *Boker–Chatterjee–Henzinger–Kupferman* *ACM TOCL* 2014, *Boker* *SIGLOG*/*ACM* `10.1145/3617576.3617578`, *The Complexity of Mean-Payoff Automaton Expression* 2012, *Boker–Henzinger* CSL 2011/2014, *What's decidable about weighted automata?* *I&C* 2020), plus `1337-solved-conjectures/CONTENTS.md` absent locally, `DBLP`/`ECCC`/`hal.science` UI, MathSciNet, and Google Scholar.
- Gate 3 must be run by an independent watcher (`watch-2`, `watch-3`, or `watch-4`); **`watch-1` is excluded from G3** on `chatterjee-doyen-henzinger-lmcs2010-nlimavg-iso-cut`.
