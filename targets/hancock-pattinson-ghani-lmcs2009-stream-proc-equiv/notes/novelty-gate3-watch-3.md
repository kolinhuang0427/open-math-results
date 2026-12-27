# Gate 3 Independent Prior-Art & Novelty Check — `hancock-pattinson-ghani-lmcs2009-stream-proc-equiv`

- **Reviewer:** `watch-3` (strictly independent Gate 3; `watch-2` excluded [G2], `watch-4` ran the prior G3 which aged past `< 60 min` — did **not** read prior `notes/` or reuse prior Gate 2/3 PDFs)
- **Target:** `targets/hancock-pattinson-ghani-lmcs2009-stream-proc-equiv/`
- **Primary Source:** Peter Hancock, Dirk Pattinson, and Neil Ghani, *"Representations of Stream Processors Using Nested Fixed Points"*, *Logical Methods in Computer Science (LMCS)* **5**(3:9), 2009, pp. 1–17 (`doi:10.2168/LMCS-5(3:9)2009`, `arXiv:0905.4813v2`, `lmcs:713`, `Zbl 1189.68031` — *not* `1551.68200`, which is Garner 2023)
- **UTC Window:** `2026-12-27T09:32:18Z` – `2026-12-27T09:34:56Z`
- **Verdict:** **`G3_PASS`** (`OPEN_SO_FAR` — `0` prior proofs or refutations determining the descriptive-set-theoretic / computability-theoretic complexity of extensional equality $\sim$ on $P_{\mathbb{N}\mathbb{N}}$ or $P_{2,2}$, `0` published errata; residuals disclosed below)

## 1. Independent VoR Verification

- **Landing page:** `https://lmcs.episciences.org/713` (`HTTP 200`, `77,745` B): confirms `0` errata/retractions and license metadata `https://arxiv.org/licenses/nonexclusive-distrib/1.0` (same as Crossref).
- **VoR PDF:** `https://lmcs.episciences.org/713/pdf` (`HTTP 200`, `238,666` B, `%PDF-1.4`, `17` pp. == published `pp. 1–17`, `47,487` UTF-8 B, `45,686` chars, SHA-256 `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533`).
  - Visually inspected **PDF p. 1**: *Logical Methods in Computer Science*, Vol. **5** (3:9) 2009, pp. 1–17; Submitted Jul. 14, 2008; Published Sep. 15, 2009; author order Peter Hancock, Dirk Pattinson, and Neil Ghani; footer `© P. Hancock, D. Pattinson, and N. Ghani`, `Creative Commons`.
  - Visually inspected **PDF p. 15 (§5)** verbatim: *"Our representations are not unique, though different representations of the same function correspond to computationally different behaviour. Interesting further work might be to investigate the equivalence relation between representations corresponding to (extensional) equality between the represented functions. The relation is clearly not decidable, and may be hyperarithmetic or worse (when the data items consumed and produced are natural numbers)."*
  - Visually inspected **PDF p. 17**: prints `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`), confirming the license discrepancy against Episciences/Crossref `nonexclusive-distrib/1.0`.
- **Self-deposit PDF:** `https://arxiv.org/pdf/0905.4813v2` (`HTTP 200`, `238,666` B, SHA-256 `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533`) — **byte-identical** to VoR, separated from non-self totals below.

## 2. Citation Graph & Metadata Checks

- **Crossref (`10.2168/LMCS-5(3:9)2009`):** `HTTP 200`, `is-referenced-by-count=18`, `update-to=None`, `updated-by=None` (`0` errata).
- **OpenAlex (`W2162015151`):** `HTTP 200`, `cited_by_count=60`, `counts_by_year`: `2026:3, 2025:5, 2024:2, 2023:4, 2021:4, 2020:3, 2019:3, 2018:6, ...`; `is_retracted=False`. (`filter=cites:` skipped per prior daily IP `429`.)
- **Semantic Scholar:** `DOI:10.2168/LMCS-5(3:9)2009/citations` returned `HTTP 429` (stopped immediately); `ARXIV:0905.4813/citations` returned `HTTP 200`, **`72/72`** citing papers (`offset=0, next=None`, incl. `2026` `arXiv:2611.22572`, `2025` `10.1145/3759538.3759654`, `arXiv:2505.11055`, `arXiv:2409.17664`, `LIPIcs.FSCD.2025.9`, `2024` `arXiv:2312.07263`, `arXiv:2307.14168`, `2023` `lmcs:10803` Garner, `2022` `entics:10374` Yoshida, `2021` `lmcs:7712` Hyvernat, `2019` Basold–Hansen).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, `28` citing DOIs (incl. `2026` `10.4230/lipics.fscd.2025.9`, `2025` `10.1145/3759538.3759654`, `10.1016/j.jlamp.2025.101071`, `2024` `10.1145/3704265`, `2023` `10.46298/lmcs-19(1:2)2023`; `10.1007/978-3-030-00389-0_12` CR-resolved as Urabe–Hasuo `arXiv:1803.06811`, scanned).
- **zbMATH (`1189.68031`):** `HTTP 502` (transient server error; disclosed in residuals).

## 3. Mandatory Registries, arXiv API, Web Queries & Local Dedup

- **arXiv API:** `ax_q1` -> `3` entries (`2211.11897`, `2106.05473`, `0905.4813v2`); `ax_q2` -> `2` entries (`2106.05473`, unrelated FPGA `1408.5386`).
- **Registries:** `HAL` `0` hits; `DataCite` `0` hits; `Figshare` `20` unrelated hits; `Zenodo` `9,256` noisy biology/poetry hits (top `6` inspected, `0` stream processors); `GitHub` issues `60,634` noisy engineering hits (top `6` inspected, `0` theory); `isitsolved.com` (`tools/isitsolved_watch.py` + `md_sm` `1,141` B) `0` hits; `lefttosolve.com` (`lts_html` `280,905` B) `0` hits; `hexagonmath.org` live sitemaps (`pages`, `2609-0`, `2610-0`, `2611-0`, `2612-0`, `2612-1`) `0` hits.
- **Local Dedup & `novelty_grep.py`:** `3,595` `TARGET.md`, `310` `CONTESTED.md`, `SIBLINGS=[]`, `RESULTS_HITS=[]`; `novelty_grep.py` across `918` `watch/snapshots/` files (incl. `gh-discovery-*.json` & `hexagon*`) returned `5` lines across `3/918` files (all false positives: Pattinson CKMP/inverse-limits targets + `Sanghani`/`Ghareghani` substrings).
- **Web queries (`6` `search_web` queries):** checked `Hancock–Pattinson–Ghani`, `0905.4813`/`LMCS-5(3:9)2009` errata, `Garner`, `Basold–Hansen`, `Ahman–Bauer`, `hyperarithmetic`, `Borel smooth`, `Pi^1_1`, `coanalytic`, `extensional equality`, `2020–2026`. `0` prior resolutions or errata found.

## 4. Full-Text `PDFKit` Scan Inventory & Context Triage

Extracted with native Swift `PDFKit` (`%PDF-` verified, exact `===PAGE` counts, lowercase 64-hex SHA-256). Regex: `hancock|pattinson|ghani|0905\.4813|lmcs-5\(3:9\)|hyperarithm|borel|analytic|coanalytic|pi\^?\{?1\}?[_ ]?1|π\s*1\s*1|Π11|extensional\s+equal|non[- ]?unique|lazy.*greedy|greedy.*lazy|bisimil|undecid|decid|smooth`.

| File | Category | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
| :--- | :--- | ---: | ---: | ---: | ---: | :--- |
| `ax_0905_4813v2_self.pdf` | Self (byte-id. VoR) | 17 | 238,666 | 47,487 | 45,686 | `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533` |
| `ax_1008_2112.pdf` | Non-self OA | 19 | 184,805 | 63,414 | 60,200 | `3e72f1e0bdaa9494ff53936475de0a593829f3510b3ed7e7f1aef9e134591653` |
| `ax_1012_4898.pdf` | Non-self OA | 20 | 281,177 | 54,600 | 52,989 | `b8f4416bd6e2bd7365e747a6e2fbe6ce8cb20e8d225af8e017b9cc6c76a8948c` |
| `ax_1101_2162.pdf` | Non-self OA | 24 | 284,841 | 69,601 | 67,606 | `6e3f8b21e34c4a7cd10401e191fc41b496e38c856cc4d27515758a45d3daf70a` |
| `ax_1109_3031.pdf` | Non-self OA | 42 | 463,704 | 125,347 | 117,302 | `1fe906515b9dc3b797dff46c99ceb30af4a6a05a25c926ccb3ae2df66e02abaf` |
| `ax_1202_3496.pdf` | Non-self OA | 11 | 144,550 | 37,381 | 36,694 | `465f6cde4d8e0f115f22bc68b25611a3bdd1867c7b165e0f8ee823b77429f953` |
| `ax_1803_06811.pdf` | Non-self OA | 47 | 589,582 | 115,918 | 104,795 | `1848e704f26053b85809c03203aa62dd32d30fa9e2a7ca093e4cc8b6f941e5e7` |
| `ax_1811_02710.pdf` | Non-self OA | 54 | 850,375 | 149,683 | 143,869 | `b4745a1f0813a9cbc2af5d976b1b199ac24c43101fb9ec27adbd6f5c6057a191` |
| `ax_2010_16302.pdf` | Non-self OA | 34 | 2,372,095 | 86,081 | 83,682 | `c9cc46a929eea4c861f73c76f742899ef1b7b73172269483a52ef531af192671` |
| `ax_2105_06024.pdf` | Non-self OA | 27 | 352,629 | 75,428 | 71,765 | `abdad2cb2f8c1755ecc2bb553ebcba68005ec1f758b62418df2cde5f103ed635` |
| `ax_2307_14168.pdf` | Non-self OA | 27 | 955,074 | 90,986 | 86,521 | `e07a327e07fc9ec6e86c6d67ae479793cef55fa675b60a8e1ef63e6c31eae06a` |
| `ax_2312_07263.pdf` | Non-self OA | 33 | 429,982 | 114,300 | 100,278 | `24896917b1f1dd6041236745344910848193a7c37bb21027da6e8f52c2455a73` |
| `ax_2409_17664.pdf` | Non-self OA | 53 | 537,193 | 112,441 | 94,101 | `4c3a918e00ec6a904e3649c67ac2857c5db6578b4d35949c9468e1ac1f8aa87b` |
| `ax_2505_11055.pdf` | Non-self OA | 17 | 1,096,756 | 51,285 | 49,398 | `ea4f08119060dfdf577ae71ab6debef676a27f3c15ec9cfa3b64cf419c77fe05` |
| `ax_2611_22572.pdf` | Non-self OA | 41 | 785,059 | 149,914 | 143,319 | `9306e563aef4f6edfa0db5dfe981bac9c48c97e514a6d99cb2d7464ace3ca4a0` |
| `bentnib_atkey13.pdf` | Non-self OA | 12 | 313,524 | 74,959 | 72,123 | `8328b6173b1529ecdedc1e1794b2072f57d496e382b72d471ae7e3b5f529fff6` |
| `cwi_28787_bh19.pdf` | Non-self OA | 50 | 548,661 | 132,330 | 126,256 | `9da1bdac20de6888c85aa46ede993ca95a4b9d5c6c47c5a3e593cb1bb75ea42d` |
| `entics_10374_yoshida22.pdf` | Non-self OA | 18 | 513,935 | 58,900 | 56,363 | `722abde93ca5dcb2c71c8ce9459ca32e95fc3e95e32be063a4d652c4cc1ad331` |
| `lmcs_10803_garner23.pdf` | Non-self OA | 24 | 547,619 | 72,627 | 70,066 | `af56491d1158a1bb1b893affe57d0a64de8c83cc6df68e1c4a4abc671c857ed3` |
| `lmcs_3118_hkr17.pdf` | Non-self OA | 51 | 564,444 | 140,297 | 134,578 | `8efa131ee66b33ef4bd81e2129a6f979abb4f02a925efd3b49b4a34c097e30b6` |
| `lmcs_6097_czajka20.pdf` | Non-self OA | 49 | 612,144 | 147,927 | 134,468 | `6fe4c0c480edf5b8943f5a29613c42c86572776f60cd75b718257ab460206c7b` |
| `lmcs_7712_hyvernat21.pdf` | Non-self OA | 30 | 685,323 | 77,403 | 73,596 | `78d08dcc38bc876f23fba1b8a4a12413c9b61f9dd70e64cd80b2811f254241d2` |
| `ub_karadais18.pdf` | Non-self OA | 30 | 276,376 | 96,381 | 90,663 | `05850c0a1d196e566af1fb1d22beb0b247eb8bb65e1056bac453b5b2375d318e` |
| `vor_lmcs713.pdf` | VoR | 17 | 238,666 | 47,487 | 45,686 | `287d7cd46ea2417f5a1e9bc162f3dcdaed9863e500e46a0a94b0827c3c3cf533` |
| **Non-self disjoint total (22)** | — | **713** | **13,389,848** | **2,097,203** | **1,970,632** | **22/22 unique** |
| **Including VoR + self (24)** | — | **747** | **13,867,180** | **2,192,177** | **2,062,004** | **23/24 unique** |

### Context Triage (`0` Real Collisions)
- **`lmcs_10803_garner23.pdf`** (Garner, *LMCS* 19(1:2) 2023): coalgebraic characterization of extensional stream processors via comodels/bimodels; `0` descriptive/computability complexity determinations of $\sim$.
- **`ax_2505_11055.pdf`** (Escardó–da Rocha Paiva–Rahli–Tosun, May 2025): hereditarily extensional equality in System T for effectful forcing.
- **`lmcs_7712_hyvernat21.pdf`** (Hyvernat, *LMCS* 17(3:13) 2021): representability for indexed containers and bisimilarity.
- **`cwi_28787_bh19.pdf`** (Basold–Hansen, *JLC* 2019): observational equivalence undecidable in general by PCP on inductive-coinductive programs (not $\sim$ on $P_{\mathbb{N}\mathbb{N}}$ codes).
- **`ax_2611_22572.pdf`** (Agarwal–Thakkar, Nov 2026), **`ax_2409_17664.pdf`** (Ahman–Bauer, *JLAMP* 2025), **`entics_10374_yoshida22.pdf`** (Yoshida 2022), **`ax_2307_14168.pdf`**, **`ax_2312_07263.pdf`**, **`ax_1803_06811.pdf`**, **`ax_1811_02710.pdf`**, **`ax_1008_2112.pdf`**, and all other `10` non-self PDFs: background citations / unrelated problems.

## 5. Disclosed Residuals

1. **`S2` DOI endpoint `429` & `OpenAlex` `filter=cites:` skipped:** `S2 DOI:10.2168/LMCS-5(3:9)2009/citations` returned `HTTP 429` (stopped immediately), mitigated by `S2 ARXIV:0905.4813/citations` (`HTTP 200`, `72/72` citers, `next=None`) and `OCv2` (`28` DOIs); `OpenAlex filter=cites:` skipped (prior daily IP `429`).
2. **`zbMATH` `502`:** `api.zbmath.org` returned transient `HTTP 502` on `an:1189.68031`.
3. **Closed / `403` / unretrieved citers not full-text scanned:** `nott_capretta17.pdf` (`HTTP 403`), `nott_capretta16.pdf` (`HTTP 403`), `LIPIcs.FSCD.2025.9` / `LIPIcs.MFCS.2023.37` (not fetched from `drops.dagstuhl.de`), `10.1145/3759538.3759654`, `10.1145/2603088.2603132`, `10.1145/2603088.2603106`, `10.1007/978-3-642-39634-2_27`, `10.1016/j.entcs.2009.07.081`, and `10.1007/978-3-642-25318-8_26` — title/metadata-level only.
