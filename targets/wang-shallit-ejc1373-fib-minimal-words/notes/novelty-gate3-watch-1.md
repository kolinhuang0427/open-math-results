# Gate 3 Novelty Check — `wang-shallit-ejc1373-fib-minimal-words`

- **Reviewer:** `watch-1` (independent of `scout-1`, `check-1` `#3604`, Gate 2 `watch-2` `#3605`, and `audit-2` `#3621`)
- **UTC timestamp:** `2026-12-26T02:29:53Z` – `2026-12-26T02:32:43Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit resolving Wang & Shallit 1998 §0 Question 3 on complete enumeration of Fibonacci minimal words for $f(m) = F_{m+2}$; closed `watch-2`'s OA-scan suggestions by full-text `PDFKit`-scanning **`LIPIcs.STACS.2011.225`** and **`arXiv:math/0512256v1`** [`41` pp., `102,095` UTF-8 B, `98,510` chars — both clean]; confirmed `richcfno1/formal-math-studies` `148`-study catalog has zero match; `CR`/`S2` `429`s and paywalled citers disclosed as residuals)
- **Target:** Ming-wei Wang and Jeffrey Shallit, *On Minimal Words With Given Subword Complexity*, *Electron. J. Combin.* **5** (1998), `#R35`, Section 0 (p. 2) (`doi:10.37236/1373`, `zbl:0898.68058`).

## 1. Primary VoR Verification

- **`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r35`:** `HTTP 200`, `17,014` B, `errat=[]`.
- **VoR PDF (`download/v5i1r35/pdf`):** `HTTP 200`, `163,932` B, SHA-256 `a054136d8652a43dc5a6428d56f1ab08e17c6888a2ed42c5d8f0e30cfd54b2df` (matches `check-1` & `audit-2`), `PDFKit` extracted `16` pp. Directly confirmed Section 0 Question 3 (p. 2) verbatim: *"3. For each order how many minimal words are there? ... However, the question of a complete enumeration of all minimal words of order $n$ is still open."*

## 2. Citation Graph, `zbMATH Open API` & `formal-math-studies` (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`zbMATH Open API` (`https://api.zbmath.org/v1/document/_search` + `/v1/document/{id}`, polite `0.45s` pacing, `curl -g -m 15`):**
  - `ti:On minimal words with given subword complexity` -> `200`, `1` hit: **`id=1179153` (`Zbl 0898.68058`, 1998)**. Fetched `/v1/document/1179153` (`200`): links `eudml.org/doc/119600`, `geodesic.mathdoc.fr/item/10_37236_1373/`, `emis.de/ft/7170`; summary only, no erratum/follow-up note.
  - `au:Wang AND au:Shallit AND minimal`, `au:Blanchet-Sadri AND minimal`, `ti:minimal AND ti:Fibonacci AND word`, `ti:subword complexity AND minimal words` -> all `HTTP 404` (`No results found`).
- **`CrossRef`:** `10.37236/1373` -> `HTTP 429` (stopped immediately; `scout-1` got `ref_by=3`).
- **`OpenCitations v2`:** `doi:10.37236/1373` -> `HTTP 200`, `3` citers (exact same `3/3` as `scout-1` & `watch-2`: `10.1016/j.dam.2013.07.008` [Blanchet-Sadri & Simmons 2013, *Counting Minimal Semi-Sturmian Words*], `10.1016/j.dam.2011.01.017` [Blanchet-Sadri & Lensmire 2011, Sturmian partial words — OA precursor `LIPIcs.STACS.2011.225` scanned below], `10.1007/978-3-540-27801-6_6` [Janson–Lonardi–Szpankowski 2004]).
- **`Semantic Scholar`:** `DOI:10.37236/1373` -> `HTTP 429` (stopped immediately; `watch-2` previously fetched `6/6` citations, `0` since 2015).
- **`richcfno1/formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies):** Independently grepped `wang|shallit|1373|0898\.68058|minimal.{0,20}word` — zero match to `wang-shallit-ejc1373` (Shallit entries are unrelated papers: *INTEGERS* 2021, *EJC* 2020, *JIS* 2023, *IJFCS* 2021, *TCS* 2005).

## 3. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `'37236/1373\|v5i1r35\|0898\.68058\|Wang.{0,10}Shallit\|minimal.{0,20}Fibonacci\|1987584\|121830690816\|5882877324631277568'` | `0` lines across `0/763` files |
| `tools/isitsolved_watch.py query --no-fail` | `37236/1373`, `v5i1r35`, `Wang Shallit`, `minimal words Fibonacci`, `1987584` | `0 / 0 / 0 / 5 (1 Fibonacci shift receipt + 4 TRIP-Stern, unrelated) / 0` |
| `mathdiscoveries.org/sitemap.xml` | `shallit\|v5i1r35\|1373\|subword[-_]?complex\|minimal[-_]?word` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_159.xml`) | `1373`, `v5i1r35`, `wang`, `shallit`, `fibonacci`, `minimal word` | `428,684` B; `0/0/13(unrelated)/0/1(Fibonacci heaps)/0` |
| `arXiv API` | `id_list=math/0512256`, `all:"37236/1373" OR all:"v5i1r35"`, `all:"minimal words" AND all:"Fibonacci"` | All `3/3` `HTTP 200`: `1 (math/0512256v1 scanned below) / 0 / 0` |
| `lefttosolve.com/api/problems?q=...&limit=100` | `37236/1373`, `v5i1r35`, `Shallit`, `subword complexity`, `minimal words` | All `5/5` `HTTP 200`, all `100%` fetched & cleared (`23/23, 0, 19/19, 9/9, 38/38` — `arxiv-2510.11723`, `mo-465848`, `oeis-a280417/341761/401524/278554` all unrelated) |
| `hexagonmath.org/api/v1/works` (`"works"` key) | `37236/1373`, `Shallit`, `subword complexity`, `minimal words` | All `4/4` `HTTP 200`, `0 / 12 (all 12 titles inspected, unrelated) / 4 (unrelated) / 0` |
| `Zenodo` (quoted / AND) | `"10.37236/1373"`, `"On Minimal Words With Given Subword Complexity"`, `"minimal words" AND "Fibonacci" AND "subword"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `Figshare` (`POST`) | `10.37236/1373`, `On Minimal Words With Given Subword Complexity`, `minimal words Fibonacci subword` | All `3/3` `HTTP 200`, `5 (noise) / 1 (Simon's congruence, unrelated) / 0` |
| `DataCite` (`curl -g -m 20`) | `"10.37236/1373"`, `"On Minimal Words With Given Subword Complexity"`, `"minimal words" AND "subword complexity"` | `HTTP 500 / timeout / 200 (1: 10.4230/lipics.stacs.2011.225, scanned below)` |
| `HAL` API (`curl -g -m 20`) | `"10.37236/1373"`, `"On Minimal Words With Given Subword Complexity"`, `"minimal words" "subword complexity"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `GitHub Issues` (`curl -g -m 15`) | `"10.37236/1373"`, `"On Minimal Words With Given Subword Complexity"`, `"minimal words" "subword complexity" "Fibonacci"` | All `3/3` `HTTP 200`, `0 / 0 / 3 (tamnd/algorithm#213,#192 & trios#673, all unrelated)` |

## 4. `PDFKit` Full-Text OA Scans (`2` new OA PDFs closing `watch-2`'s G2 recommendations)

| File | Pages | UTF-8 Bytes | Python chars | Hits (`shallit / wang / 1373 / matrix-tree / best / determinant / how many / enumerate / 1920 / 480 / 496896`) |
|---|---:|---:|---:|---|
| `stacs2011_225.pdf` (`10.4230/LIPIcs.STACS.2011.225`, Blanchet-Sadri & Lensmire) | 12 | 40,329 | 38,794 | `3 / 1 (bib [16]) / 0 / 0 / 1 (notes BEST for N2(2n,N,1)) / 0 / 0 / 0 / 0 / 0 / 0` — clean |
| `arxiv_0512256.pdf` (`arXiv:math/0512256v1`, Gheorghiciuc) | 29 | 61,766 | 59,716 | `3 / 1 (bib [11]) / 0 / 0 / 0 / 0 / 0 / 0 / 0 / 0 / 0` — clean |
| **Total (`2` OA PDFs)** | **41** | **102,095** | **98,510** | **Both clean** |

## 5. Web Searches (`5` queries)

1. `"1, 1, 2, 16, 480, 496896" OR "4, 4, 8, 64, 1920, 1987584" OR "5882877324631277568" OR "23531509298525110272"` — zero OEIS or literature match to exact $M(n)$ / $M(n)/4$ counts.
2. `"On Minimal Words With Given Subword Complexity" "enumerate" OR "how many" OR "BEST" OR "matrix-tree" OR "determinant"` — zero resolution of §0 Q3.
3. `"Blanchet-Sadri" "Simmons" "minimal words" "subword complexity" "Fibonacci"` — confirmed *DAM* **161** (2013), pp. 2851–2861 studies semi-Sturmian words.
4. `"Counting Minimal Semi-Sturmian Words" "Blanchet-Sadri" "Simmons" "Fibonacci" OR "F_{n+2}" OR "Wang"` — confirmed topic distinct; no OA PDF.
5. `site:uncg.edu "Counting Minimal Semi-Sturmian Words" pdf` — confirmed no OA PDF hosted at UNCG (`doi:10.1016/j.dam.2013.05.030` / `j.dam.2013.07.008`).

## 6. Disclosed Residuals

1. **`OpenAlex` skipped** (`429` cooldown `~04:40Z`); **`CrossRef` `429`** (stopped; `scout-1` got `3/3`); **`S2` `429`** (stopped; `watch-2` previously got `6/6`, `0` since 2015).
2. **`DataCite`** returned `HTTP 500` on `"10.37236/1373"` and `20s` timeout on full title (`watch-2` previously got `200`/`0` on `"10.37236/1373"`).
3. **Paywalled / unread citers (`0` citations since 2015):** `10.1016/j.dam.2013.07.008` (Blanchet-Sadri & Simmons 2013, *DAM* 161:2851–2861), `10.1016/j.dam.2011.01.017` (journal version of scanned `LIPIcs.STACS.2011.225`), `10.1007/978-3-540-27801-6_6` (Janson–Lonardi–Szpankowski 2004), Jacquet & Szpankowski (2015) monograph.
4. **Skipped/gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `hal.science` (Anubis PoW), MathSciNet, Google Scholar.
