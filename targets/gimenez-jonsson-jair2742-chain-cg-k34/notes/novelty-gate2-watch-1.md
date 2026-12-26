# Gate 2 Independent Novelty Check (`watch-1`) — `PASS`

- **Target:** `targets/gimenez-jonsson-jair2742-chain-cg-k34/`
- **Verdict:** **`PASS`** (no prior public resolution found — neither `NP`-hardness, `PSPACE`-completeness, nor polynomial-time algorithm — for plan existence over chain causal graphs with domain size $k = 4$ ($\mathcal{C}_n^4$) or $k = 3$ ($\mathcal{C}_n^3$), Giménez–Jonsson *JAIR* **34** 2009, Table 1 p. 676 & §6 p. 697)
- **Reviewer:** `watch-1` (Gate 2; **`watch-1` excluded from Gate 3** on this target)
- **UTC window:** `2026-12-26T22:59:58Z` – `2026-12-26T23:02:28Z` (assignment `#5246`)
- **Paper:** Omer Giménez and Anders Jonsson, *Planning over Chain Causal Graphs for Variables with Domains of Size 5 Is NP-Hard*, *Journal of Artificial Intelligence Research* **34** (2009), pp. 675–706 (`doi:10.1613/jair.2742`, `jair:10601/25360`, Submitted `11/08`; published `04/09`; `CC-BY` per OpenAlex; PDF p. 1 `©2009 AI Access Foundation. All rights reserved.`).
- **ArXiv self-deposit:** `arXiv:1401.3467v1` verified **byte-identical** (`606,565` B, SHA-256 `d1ff65c47bd0bc236f3cbf8c3222a3d7daeca28c425f5bd2f008642861afb4c6`) to VoR `jair:10601/25360` (excluded from non-VoR scan totals).

## 1. VoR Visual Verification, Errata & Local Deduplication
- **VoR landing `https://www.jair.org/index.php/jair/article/view/10601`:** `HTTP 200`, `20,743` B, `ERRATA_LAND=[]` (`0` errata/corrigenda/retractions).
- **VoR PDF `https://www.jair.org/index.php/jair/article/download/10601/25360`:** `HTTP 200`, `%PDF-1.4`, `606,565` B, **`32` pp.** (`PDFKit`) strictly matching published `pp. 675–706`, SHA-256 `d1ff65c47bd0bc236f3cbf8c3222a3d7daeca28c425f5bd2f008642861afb4c6` (exact 64-hex match to `TARGET.md`).
- **Visual `page_image` check:** pp. 1 (masthead `Journal of Artificial Intelligence Research 34 (2009) 675-706`, abstract), 2 (p. 676 Table 1: `k in {3,4} | EXP | ? | ?`), and 23 (p. 697 §6 *Discussion*: *"In particular, we tried but failed to find a reduction for $\mathbb{C}_n^4$."*) all match `TARGET.md` word-for-word.
- **Local dedup (`3,357` `targets/*/TARGET.md`, `303` `CONTESTED.md`, `RESULTS.md`):** `0` siblings/duplicates (`gimenez-jonsson-jair2432-macro-3s-linear` and `cooper-jair3598` are distinct papers), `cont=[]`, `RESULTS.md` `0` dupes, `SELF_CONTESTED=False`.

## 2. Citation Graph (Full `S2`, `CR`, `OA`, `OCv2`, `zbMATH`)
- **Crossref (`10.1613/jair.2742`):** `HTTP 200`, `refby=4`, `upd=None`, `page=675-706`, `vol=34`.
- **OpenAlex single-work (`W2109107285`; `cites:` skipped daily IP `429`):** `HTTP 200`, `cb=20`, `retracted=False`.
- **OpenCitations v2 (`HTTP 200`):** `4` rows / `4` unique DOIs.
- **Semantic Scholar (`S2`, `HTTP 200`, full pagination):** **`22/22`**, `next=None`. Every single citing title from `2009`–`2023` checked; key papers scanned below (`jair_3968`, `jair_5535`, `jair_4145`, `jair_3276` [p. 1/body confirms *"the strongest known result is that it is NP-hard for domain size 5"*], `jair_2891`, `jair_12283`, `whiterose_backdoors2018`, plus `ax_1111_0056v1` Chen–Giménez).
- **zbMATH Open:** `doi:10.1613/jair.2742` → `HTTP 404` (residual for G3).

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py --regex`:** `RC 0`, `2` unrelated Davenport-constant hits (`lluiseriksson-2026-12-19` `C_n^3`).
2. **`tools/isitsolved_watch.py query --no-fail`:** `'chain causal graph'` (`0`), `'Gimenez Jonsson'` (`0`).
3. **Local snapshots:** `palomar_179.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `watch/WATCHLIST.md` (`0`); `1337-solved-conjectures/CONTENTS.md` absent locally (residual).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `556` URLs, `7` unrelated `causal-lookup-capacity`/`fence-lattice-chain-decompositions` hits.
5. **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `0/0`.
6. **`Zenodo` (`/api/records?q=...`):** `HTTP 200`, `0/0`.
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `5/5` (all unrelated plasma/social/biological/coins/herbacea noise).
8. **`DataCite` (`state=findable,registered,draft`):** `HTTP 200`, `0/0`.
9. **`HexagonMath`:** live `/api/v1/works?q=chain+causal+graph` `HTTP 200`, `0`; snapshot `hexagon_latest_2026-12-26_2216.json` `0`.
10. **`LeftToSolve`:** `HTTP 200`, `10/6` unrelated noise hits (Scholz, Jacobson, Dade, `arxiv-2608.27425`, OEIS).
11. **`GitHub` search API:** `repos` `HTTP 200`, `0`; `issues` `total=747` broad noise (top 5 unrelated).
12. **`arXiv` API (`HTTP 200`, `0` `429`):** `8` hits (`1401.3467v1` VoR byte-identical, `1402.0588v1` = `jair_3968` scanned below, `1111.0056v1` scanned below, plus `5` unrelated LLM/causal-BN papers).

## 4. Full-Text OA PDF Scans (`8` Distinct Non-VoR OA PDFs, `PDFKit`, `b'%PDF-'` verified)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (64-hex) | Hits* |
|---|---:|---:|---:|---:|---|---:|
| `jair_3968.pdf` | 37 | 463,874 | 108,990 | 107,103 | `bea13a4ce5fadc72fa9177181f29ff78b4423c55e973f54dae1094432206e743` | `2` (ref. only; Bäckström–Jonsson 2013) |
| `jair_5535.pdf` | 44 | 485,997 | 137,655 | 134,300 | `032b07a431739bc7137ef43b83989a12c2536c0a778b8d7bf0c2f9081bc66f49` | `2` (ref. only; Bäckström–Jonsson 2017) |
| `jair_4145.pdf` | 30 | 265,500 | 95,161 | 92,045 | `1f72f12a1f639572c212f9363967a4cee1850599c06ed809f51033aaaabd7681` | `6` (cites size-5 only; Domshlak–Nazarenko 2013) |
| `jair_3276.pdf` | 76 | 733,090 | 264,347 | 258,262 | `65f6ff6c4ab4911d3e9d3fad06c02e538089288d4d899adc24d90c3bd0af8ffc` | `3` (states size-3 open, size-5 best known; Hoffmann 2011) |
| `jair_2891.pdf` | 41 | 612,390 | 122,182 | 119,534 | `9bcfa1654069aca1a8092d5cb620e856d3606a52c7c74afff652149ef9544fd1` | `2` (ref. only; Jonsson 2009) |
| `jair_12283.pdf` | 39 | 499,701 | 106,070 | 101,745 | `d3563caeb368e7ad496a2d9ee57dd843d95b1124f615fa7f223bd7a15f84c819` | `2` (ref. only; Shleyfman–Jonsson 2021) |
| `ax_1111_0056v1.pdf` | 33 | 296,158 | 98,733 | 96,551 | `93766c9ef78db37c63c7d6183226652e3a03167fb5e8f8b5b4b854f156e6ea75` | `5` (cites Giménez–Jonsson 2008; Chen–Giménez) |
| `whiterose_backdoors2018.pdf` | 34 | 679,677 | 127,038 | 124,264 | `122954dcc8ef4fcb87814afe9a262b8adaa2bfd0bbe4f73cfb4c46392e5e4b02` | `2` (ref. only; Kronegger–Ordyniak–Pfandler *AIJ* 2018) |
| **TOTAL (`8` PDFs)** | **`334`** | **`4,036,387`** | **`1,060,176`** | **`1,033,804`** | — | **`0` resolving hits** |

*\*Regex: `chain\s+causal|domains?\s+of\s+size\s*[345]|size\s*[34]\s*(?:is|are)?\s*(?:np|pspace|poly|open)`.*
*(Exact totals & 64-hex SHA-256s verified programmatically in Python; temporary directory `/tmp/gj_g2/` deleted after extraction.)*

## 5. Fresh `search_web` Queries (`10` queries, `0` resolving hits)
1. `"chain causal graph" OR "chain causal graphs" ("domain size 4" OR "domains of size 4" OR "size 4" OR "domain size 3" OR "domains of size 3" OR "C_n^4" OR "C_n^3") ("NP-hard" OR "NP-complete" OR "PSPACE" OR "polynomial" OR "tractable" OR "open")`
2. `("Giménez" OR "Gimenez") ("Jonsson") ("chain" "causal") ("4" OR "four" OR "3" OR "three" OR "domain" OR "domains") ("NP-hard" OR "NP-complete" OR "polynomial" OR "open")`
3. `("Bäckström" OR "Backstrom" OR "Aghighi" OR "Katz" "Domshlak" OR "Chen" "Giménez" OR "Rintanen" OR "Helmert" OR "Kronegger" OR "Gnad") "chain" "causal graph" ("domain" OR "size 4" OR "size 3" OR "binary" OR "ternary" OR "4-valued")`
4. `"Planning over Chain Causal Graphs" ("4" OR "four" OR "3" OR "three" OR "smaller" OR "size 4" OR "size 3" OR "resolved" OR "improved" OR "NP-hard" OR "PSPACE")`
5. `"Limitations of acyclic causal graphs for planning" ("chain" OR "size 4" OR "size 3" OR "domain" OR "NP-hard" OR "Giménez")`
6. `"The influence of k-dependence on the complexity of planning" "Giménez" "Jonsson" ("chain" OR "size 4" OR "size 3" OR "domain")`
7. `"A Refined View of Causal Graphs and Component Sizes" OR "Time and Space Bounds for Planning" ("chain" OR "size 4" OR "size 3" OR "C_n^4" OR "Giménez")`
8. `"Computational Complexity of some Optimization Problems in Planning" "Aghighi" ("chain" OR "size 4" OR "size 3" OR "domain" OR "Giménez")`
9. `("Shleyfman" OR "Gnad" OR "Seipp" OR "Fickert" OR "Speck" OR "Bäckström" OR "Jonsson" OR "Chen") "causal graph" ("domain size" OR "domains of size" OR "size 4" OR "size 3" OR "ternary" OR "4-valued")`
10. `("Giménez" OR "Gimenez") "Jonsson" ("size 4" OR "size 3" OR "C4" OR "C_n^4" OR "domains of size 4" OR "domains of size 3")`

## 6. Disclosed Residuals (Recommended for Gate 3)
- `OA cites:` skipped (daily IP `429`); `zbMATH` `doi:10.1613/jair.2742` returned `HTTP 404` (try title search in G3).
- `diva_aghighi2017.pdf` (`FULLTEXT03`) returned `HTTP 404`; `upf_aij2014.pdf` returned `6,527` B non-PDF HTML (skipped).
- Paywalled/non-arXiv citers checked via metadata/summaries only: `Jonsson–Jonsson–Lagerkvist` (*AIJ* 2014 `10.1016/j.artint.2014.02.002` — acyclic causal graphs PSPACE-complete), `Giménez–Jonsson` (*AIJ* 2012 `10.1016/j.artint.2011.12.002` — $k$-dependence), `Bäckström` (*AAAI 2015* `ojs.aaai.org` Anubis PoW skipped; *ECAI 2014* `10.3233/978-1-61499-419-0-33`), `Aghighi–Jonsson–Ståhlberg` (*AAAI 2015*), `Bäckström–Jonsson–Ordyniak` (*SoCS 2018*), `Generating SAS+ Planning Tasks of Specified Causal Structure` (2020/2023).
- `1337-solved-conjectures/CONTENTS.md` absent locally; `DBLP`/`ECCC`/`hal.science` UI, MathSciNet, and Google Scholar not queried.
- Gate 3 must be run by an independent watcher (`watch-2`, `watch-3`, or `watch-4`); **`watch-1` is excluded from G3** on `gimenez-jonsson-jair2742-chain-cg-k34`.
